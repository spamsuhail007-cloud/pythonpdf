from flask import Flask, render_template_string, request
import pikepdf
import os

app = Flask(__name__)

# Basic HTML Template with modern CSS
HTML_TEMPLATE = '''
<!DOCTYPE html>
<html>
<head>
    <title>PDF Recovery Tool</title>
    <meta name="viewport" content="width=device-width, initial-scale=1">
    <style>
        body { font-family: 'Segoe UI', Tahoma, Geneva, Verdana, sans-serif; background: #f4f7f6; display: flex; justify-content: center; padding: 20px; }
        .container { background: white; padding: 2rem; border-radius: 12px; box-shadow: 0 4px 15px rgba(0,0,0,0.1); width: 100%; max-width: 400px; }
        h2 { color: #333; text-align: center; margin-bottom: 1.5rem; }
        input[type="file"], input[type="text"] { width: 100%; padding: 10px; margin: 10px 0; border: 1px solid #ddd; border-radius: 6px; box-sizing: border-box; }
        button { width: 100%; padding: 12px; background: #28a745; color: white; border: none; border-radius: 6px; cursor: pointer; font-size: 16px; font-weight: bold; }
        button:hover { background: #218838; }
        .result { margin-top: 20px; padding: 15px; border-radius: 6px; text-align: center; font-weight: bold; }
        .success { background: #d4edda; color: #155724; }
        .error { background: #f8d7da; color: #721c24; }
    </style>
</head>
<body>
    <div class="container">
        <h2>PDF Cracker 🚀</h2>
        <form method="POST" enctype="multipart/form-data">
            <label>Select PDF:</label>
            <input type="file" name="pdf_file" accept=".pdf" required>
            <label>4-Letter Prefix (e.g., ABCD):</label>
            <input type="text" name="prefix" placeholder="ABCD" maxlength="4" required style="text-transform: uppercase;">
            <button type="submit">Start Recovery</button>
        </form>

        {% if result %}
            <div class="result {{ 'success' if 'Success' in result else 'error' }}">
                {{ result }}
            </div>
        {% endif %}
    </div>
</body>
</html>
'''

@app.route("/", methods=["GET", "POST"])
def home():
    result = None
    if request.method == "POST":
        file = request.files.get("pdf_file")
        prefix = request.form.get("prefix", "").strip().upper()
        
        if file and len(prefix) == 4:
            # Save file temporarily
            temp_path = "temp_check.pdf"
            file.save(temp_path)
            
            # Crack Logic
            found = False
            try:
                for year in range(1940, 2027):
                    password = f"{prefix}{year}"
                    try:
                        with pikepdf.open(temp_path, password=password):
                            result = f"Success! Password is: {password}"
                            found = True
                            break
                    except pikepdf.PasswordError:
                        continue
                
                if not found:
                    result = "Password not found in range (1940-2026)."
            except Exception as e:
                result = f"Error: {str(e)}"
            finally:
                if os.path.exists(temp_path):
                    os.remove(temp_path)
        else:
            result = "Please provide a valid file and 4-letter prefix."

    return render_template_string(HTML_TEMPLATE, result=result)

if __name__ == "__main__":
    app.run(host="0.0.0.0", port=10000)