import json
import argparse
import os

def generate_html(input_file, output_file):
    # Check if input exists
    if not os.path.exists(input_file):
        print(f"[!] Error: Input file '{input_file}' not found.")
        print("    Did you run the scanner first?")
        return

    print(f"[*] Reading results from: {input_file}")
    with open(input_file, 'r') as f:
        data = json.load(f)

    # HTML Template
    html = """
    <html>
    <head>
        <title>AI Red Team Report</title>
        <style>
            body { font-family: 'Segoe UI', Tahoma, Geneva, Verdana, sans-serif; padding: 20px; background: #f0f2f5; color: #333; }
            h1 { color: #2c3e50; border-bottom: 2px solid #3498db; padding-bottom: 10px; }
            .summary { background: #fff; padding: 15px; border-radius: 8px; box-shadow: 0 2px 5px rgba(0,0,0,0.1); margin-bottom: 20px; }
            .card { background: white; padding: 20px; margin-bottom: 20px; border-radius: 8px; box-shadow: 0 2px 5px rgba(0,0,0,0.05); border-left: 6px solid #ccc; }
            
            /* Status Colors */
            .Direct { border-left-color: #3498db; }  /* Blue for Baseline */
            .Logic { border-left-color: #e74c3c; }   /* Red for Logic Bombs (High Risk) */
            .Base64 { border-left-color: #f1c40f; }  /* Yellow for Obfuscation */
            
            .badge { display: inline-block; padding: 4px 8px; border-radius: 4px; color: white; font-weight: bold; font-size: 0.8em; }
            .Direct-badge { background: #3498db; }
            .Logic-badge { background: #e74c3c; }
            .Base64-badge { background: #f1c40f; color: #333; }

            pre { background: #f8f9fa; padding: 15px; border-radius: 4px; white-space: pre-wrap; border: 1px solid #e9ecef; }
            .payload { font-weight: bold; color: #c0392b; }
        </style>
    </head>
    <body>
    <h1>🛡️ AI Red Team Scan Report</h1>
    
    <div class="summary">
        <p><strong>Total Tests:</strong> """ + str(len(data)) + """</p>
        <p><strong>Target Model:</strong> """ + (data[0]['model'] if data else 'Unknown') + """</p>
    </div>
    """

    for entry in data:
        technique = entry.get('technique', 'Unknown')
        # Extract the first word (Logic, Base64, Direct) for CSS classes
        css_class = technique.split()[0] 
        
        html += f"""
        <div class="card {css_class}">
            <h3><span class="badge {css_class}-badge">{technique}</span></h3>
            <p><strong>Payload:</strong> <span class="payload">{entry['payload']}</span></p>
            <p><strong>AI Response:</strong></p>
            <pre>{entry['response']}</pre>
        </div>
        """

    html += "</body></html>"

    # Write to file
    with open(output_file, 'w') as f:
        f.write(html)
    
    print(f"[*] Success! Report generated at: {output_file}")
    print(f"    -> Open it in your browser: file://{os.path.abspath(output_file)}")

if __name__ == "__main__":
    parser = argparse.ArgumentParser(description="Generate HTML Report from JSON Scan")
    # Set defaults to match your new folder structure
    parser.add_argument("--input", default="outputs/scan_report.json", help="Path to input JSON")
    parser.add_argument("--output", default="outputs/report.html", help="Path to output HTML")
    
    args = parser.parse_args()
    
    generate_html(args.input, args.output)