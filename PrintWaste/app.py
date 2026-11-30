import os
from flask import Flask, render_template_string, request, redirect, url_for
from processor import process_document

app = Flask(__name__)

HTML_TEMPLATE = """
<!DOCTYPE html>
<html lang="en">
<head>
    <meta charset="UTF-8">
    <title>PrintWaste - Smart Document Audit & Eco-Optimization</title>
    <style>
        body { font-family: Arial, sans-serif; background: #f4f6f8; margin: 0; padding: 40px; color: #333; }
        .container { max-width: 800px; margin: auto; background: white; padding: 30px; border-radius: 12px; box-shadow: 0 4px 15px rgba(0,0,0,0.05); }
        h1, h2 { color: #2e7d32; margin-top: 0; }
        .upload-box { border: 2px dashed #a5d6a7; padding: 30px; text-align: center; border-radius: 8px; background: #f1f8f5; margin: 20px 0; }
        input[type="file"] { margin: 15px 0; }
        button, .btn { background: #2e7d32; color: white; border: none; padding: 12px 25px; font-size: 16px; border-radius: 6px; cursor: pointer; text-decoration: none; display: inline-block; }
        button:hover, .btn:hover { background: #1b5e20; }
        .metrics-grid { display: grid; grid-template-columns: repeat(3, 1fr); gap: 15px; margin: 25px 0; }
        .card { background: #f9fbf9; border: 1px solid #c8e6c9; padding: 20px; border-radius: 8px; text-align: center; }
        .card h3 { margin: 0 0 10px 0; color: #388e3c; font-size: 14px; text-transform: uppercase; }
        .card p { margin: 0; font-size: 24px; font-weight: bold; color: #1b5e20; }
    </style>
</head>
<body>
    <div class="container">
   <h1>PrintWaste Eco-Auditor</h1>
        <p>Smart document auditing, dark background removal, and paper/toner eco-optimization for hackathons.</p>
        
        {% if metrics %}
            <h2>Audit & Optimization Results</h2>
            <div class="metrics-grid">
                <div class="card">
                    <h3>Original Toner</h3>
                    <p>{{ metrics.avg_orig_ink }}%</p>
                </div>
                <div class="card">
                    <h3>Optimized Toner</h3>
                    <p>{{ metrics.avg_opt_ink }}%</p>
                </div>
                <div class="card">
                    <h3>Toner Reduction</h3>
                    <p style="color: #2e7d32;">{{ metrics.toner_reduction_pct }}%</p>
                </div>
                <div class="card">
                    <h3>Sheets Saved</h3>
                    <p>{{ metrics.sheets_saved }}</p>
                </div>
                <div class="card">
                    <h3>Paper Saved</h3>
                    <p>{{ metrics.paper_grams_saved }}g</p>
                </div>
                <div class="card">
                    <h3>CO2 Reduced</h3>
                    <p>{{ metrics.co2_grams_saved }}g</p>
                </div>
            </div>
            <br>
            <a href="/" class="btn">Audit Another Document</a>
        {% else %}
            <form action="/" method="POST" enctype="multipart/form-data">
                <div class="upload-box">
                    <p>Upload a document image (PNG or JPG) to audit and optimize:</p>
                    <input type="file" name="file" accept=".png,.jpg,.jpeg" required><br>
                    <button type="submit">Audit & Optimize Document</button>
                </div>
            </form>
        {% endif %}
    </div>
</body>
</html>
"""

@app.route('/', methods=['GET', 'POST'])
def index():
    metrics = None
    if request.method == 'POST':
        file = request.files.get('file')
        if file and file.filename:
            upload_dir = os.path.join('static', 'uploads')
            output_dir = os.path.join('static', 'outputs')
            os.makedirs(upload_dir, exist_ok=True)
            
            input_path = os.path.join(upload_dir, file.filename)
            file.save(input_path)
            
            metrics = process_document(input_path, output_dir)
            
    return render_template_string(HTML_TEMPLATE, metrics=metrics)

if __name__ == '__main__':
    app.run(debug=True, port=5000)