# PrintWaste - Smart Document Audit & Eco-Optimization

PrintWaste is a full-stack computer vision and web application designed to audit documents before printing, automatically stripping ink-heavy backgrounds and quantifying real-time environmental savings. Built for Arbiter Hacks V1.

## Inspiration & Problem

Modern students and professionals print hundreds of pages weekly—often containing dark lecture slide backgrounds, heavy non-essential graphics, and unoptimized margins. Printing dark backgrounds consumes excessive toner and produces non-recyclable, heavily saturated waste paper. 

PrintWaste solves this by auditing documents prior to printing, automatically stripping ink-heavy backgrounds and quantifying real-time environmental savings.

## Key Features

* **Automated Ink & Toner Auditing:** Analyzes pixel density and grayscale luminance values to calculate original ink coverage vs. optimized coverage.
* **Smart Background Removal:** Uses computer vision thresholding to strip dark slide backgrounds while preserving crisp, readable text and diagrams.
* **Real-Time Environmental Impact Dashboard:** Calculates exact toner reduction percentages, sheets saved, paper weight saved (in grams), and $CO_2$ emissions prevented.
* **Lightweight Self-Contained Architecture:** Engineered for rapid local deployment with zero external template dependency bottlenecks.

## Tech Stack

* **Backend:** Python 3.11, Flask
* **Computer Vision & Math:** OpenCV (`cv2`), NumPy
* **Frontend:** HTML5, CSS3 (Responsive Grid Metrics Dashboard)

## Getting Started

### Prerequisites
* Ensure you have Python 3.8+ installed on your machine.

### Installation & Setup
1. Clone the repository:
   ```bash
   git clone [https://github.com/ayeshaazahidd0-stack/-PrintWaste-Smart-Document-Audit-Eco-Optimization.git](https://github.com/ayeshaazahidd0-stack/-PrintWaste-Smart-Document-Audit-Eco-Optimization.git)
