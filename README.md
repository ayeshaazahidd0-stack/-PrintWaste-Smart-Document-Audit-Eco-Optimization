🌱 PrintWaste: Smart Document Audit & Eco-OptimizationBuilt for Arbiter Hacks V1PrintWaste is an automated computer vision auditing and eco-optimization web application designed to eliminate unnecessary ink, toner, paper, and carbon waste before a document ever reaches the printer.
💡 The Problem & InspirationStudents, researchers, and offices print millions of pages daily—often containing dark lecture slide backgrounds, heavy non-essential graphics, and unoptimized margins. Printing dark backgrounds consumes excessive toner and produces non-recyclable, heavily saturated waste paper. PrintWaste audits documents prior to printing, automatically stripping ink-heavy backgrounds and quantifying real-time environmental savings.
✨ Key FeaturesAutomated Ink & Toner Auditing: Analyzes pixel density and grayscale luminance values to calculate original ink coverage vs. optimized coverage.Smart Background Removal: Uses computer vision thresholding to strip dark slide backgrounds while preserving crisp, readable text and diagrams.Real-Time Environmental Impact Dashboard: Calculates exact toner reduction percentages, sheets saved, paper weight saved (in grams), and $\text{CO}_2$ emissions prevented.Lightweight Self-Contained Architecture: Engineered for rapid local deployment with zero external template dependency bottlenecks.
🛠️ Tech StackBackend: Python 3.11, FlaskComputer Vision & Math: OpenCV (cv2), NumPyFrontend: HTML5, CSS3 (Responsive Grid Metrics Dashboard)
🚀 Getting StartedPrerequisitesEnsure you have Python 3.8+ installed on your machine.Installation & SetupClone the repository:(https://github.com/ayeshaazahidd0-stack/-PrintWaste-Smart-Document-Audit-Eco-Optimization)
cd PrintWaste
Install the required dependencies:pip install -r requirements.txt
Run the application:python app.py
Access the dashboard:
Open your web browser and navigate to http://127.0.0.1:5000, upload any document image (.png or .jpg), and view your real-time eco-optimization metrics.📁 Project StructurePrintWaste/
├── app.py              # Main Flask web server and embedded metrics dashboard
├── processor.py        # OpenCV image processing and environmental impact engine
├── requirements.txt    # Python package dependencies
└── README.md           # Project documentation
🔮 What's Next for PrintWasteBatch Folder Processing: Support for auditing entire folders of lecture slides simultaneously.Direct Printer Driver Integration: Intercepting print jobs at the OS level to suggest eco-optimization automatically.Institutional Analytics: Tracking cumulative departmental paper and carbon savings across university campuses.
