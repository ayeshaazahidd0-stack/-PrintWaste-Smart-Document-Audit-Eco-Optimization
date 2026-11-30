import os
import cv2
import numpy as np


def calculate_ink_coverage(img_bgr):
    """Calculate percentage of page covered in ink/toner (0% = pure white, 100% = solid black)."""
    gray = cv2.cvtColor(img_bgr, cv2.COLOR_BGR2GRAY)
    ink_density = (255.0 - gray.astype(np.float32)) / 255.0
    ink_density[ink_density < 0.05] = 0.0
    coverage_pct = float(np.mean(ink_density) * 100.0)
    return round(coverage_pct, 2), gray


def generate_toner_heatmap(gray):
    """Create a visual heatmap showing high toner/ink waste zones."""
    ink_intensity = 255 - gray
    heatmap = cv2.applyColorMap(ink_intensity, cv2.COLORMAP_JET)
    white_mask = gray > 240
    heatmap[white_mask] = [245, 247, 250]
    return heatmap


def optimize_page_image(img_bgr, strip_dark_bg=True, crop_margins=True, eco_draft=True):
    """Clean dark backgrounds, crop dead whitespace margins, and reduce excess toner density."""
    gray = cv2.cvtColor(img_bgr, cv2.COLOR_BGR2GRAY)
    mean_brightness = np.mean(gray)

    if strip_dark_bg and mean_brightness < 115:
        gray = 255 - gray

    if strip_dark_bg:
        kernel = cv2.getStructuringElement(cv2.MORPH_RECT, (25, 25))
        bg = cv2.morphologyEx(gray, cv2.MORPH_CLOSE, kernel)
        diff = 255 - cv2.absdiff(gray, bg)
        if mean_brightness < 115:
            cleaned = np.where(gray > 180, 255, gray)
        else:
            cleaned = np.where((gray > 165) & (diff > 225), 255, gray)
    else:
        cleaned = gray.copy()

    if eco_draft:
        edges = cv2.Canny(cleaned, 80, 180)
        edges_dilated = cv2.dilate(edges, np.ones((2, 2), np.uint8), iterations=1)
        thick_fill_mask = (cleaned < 80) & (edges_dilated == 0)
        cleaned[thick_fill_mask] = np.clip(cleaned[thick_fill_mask] + 55, 0, 255)

    whitespace_saved_pct = 0.0
    if crop_margins:
        inv = 255 - cleaned
        _, thresh = cv2.threshold(inv, 20, 255, cv2.THRESH_BINARY)
        coords = cv2.findNonZero(thresh)
        if coords is not None:
            x, y, w, h = cv2.boundingRect(coords)
            orig_area = cleaned.shape[0] * cleaned.shape[1]
            pad = 20
            x1 = max(0, x - pad)
            y1 = max(0, y - pad)
            x2 = min(cleaned.shape[1], x + w + pad)
            y2 = min(cleaned.shape[0], y + h + pad)
            cropped = cleaned[y1:y2, x1:x2]
            new_area = cropped.shape[0] * cropped.shape[1]
            if new_area > 0.15 * orig_area:
                whitespace_saved_pct = round((1.0 - (new_area / orig_area)) * 100.0, 1)
                cleaned = cropped

    optimized_bgr = cv2.cvtColor(cleaned, cv2.COLOR_GRAY2BGR)
    return optimized_bgr, whitespace_saved_pct


def process_document(input_path, output_dir, pages_per_sheet=2, strip_dark_bg=True, crop_margins=True, eco_draft=True):
    """Full end-to-end audit and optimization pipeline for image files."""
    os.makedirs(output_dir, exist_ok=True)
    raw_pages = []

    img = cv2.imread(input_path)
    if img is not None:
        raw_pages.append(img)

    if not raw_pages:
        raise ValueError("Could not read image. Please upload a PNG or JPG file for your demo!")

    orig_coverages = []
    opt_coverages = []
    whitespace_savings = []
    optimized_pages = []

    for idx, page_img in enumerate(raw_pages):
        orig_cov, orig_gray = calculate_ink_coverage(page_img)
        opt_img, ws_saved = optimize_page_image(
            page_img,
            strip_dark_bg=strip_dark_bg,
            crop_margins=crop_margins,
            eco_draft=eco_draft,
        )
        opt_cov, opt_gray = calculate_ink_coverage(opt_img)

        orig_coverages.append(orig_cov)
        opt_coverages.append(opt_cov)
        whitespace_savings.append(ws_saved)
        optimized_pages.append(opt_img)

        if idx == 0:
            cv2.imwrite(os.path.join(output_dir, "preview_before.png"), page_img)
            cv2.imwrite(os.path.join(output_dir, "preview_heatmap.png"), generate_toner_heatmap(orig_gray))
            cv2.imwrite(os.path.join(output_dir, "preview_after.png"), opt_img)

    orig_sheets = len(raw_pages)
    new_sheets = max(1, orig_sheets // pages_per_sheet)
    sheets_saved = max(0, orig_sheets - new_sheets)
    paper_reduction_pct = round((sheets_saved / orig_sheets) * 100.0, 1) if orig_sheets else 0.0

    avg_orig_ink = round(float(np.mean(orig_coverages)), 1)
    avg_opt_ink = round(float(np.mean(opt_coverages)), 1)
    effective_opt_ink_per_sheet = round(avg_opt_ink * (new_sheets / max(orig_sheets, 1)), 1)
    toner_reduction_pct = round(
        max(0.0, ((avg_orig_ink - effective_opt_ink_per_sheet) / max(avg_orig_ink, 0.1)) * 100.0), 1
    )

    toner_grams_saved = round(max(0.0, (avg_orig_ink * orig_sheets - avg_opt_ink * new_sheets) * 0.01), 2)
    paper_grams_saved = round(sheets_saved * 5.0, 1)
    co2_grams_saved = round(sheets_saved * 4.5 + toner_grams_saved * 12.0, 1)

    return {
        "orig_sheets": orig_sheets,
        "new_sheets": new_sheets,
        "sheets_saved": sheets_saved,
        "paper_reduction_pct": paper_reduction_pct,
        "avg_orig_ink": avg_orig_ink,
        "avg_opt_ink": effective_opt_ink_per_sheet,
        "toner_reduction_pct": toner_reduction_pct,
        "avg_whitespace_cropped": round(float(np.mean(whitespace_savings)), 1),
        "toner_grams_saved": toner_grams_saved,
        "paper_grams_saved": paper_grams_saved,
        "co2_grams_saved": co2_grams_saved,
        "class_scale_sheets": sheets_saved * 50,
        "class_scale_toner_g": round(toner_grams_saved * 50, 1),
    }