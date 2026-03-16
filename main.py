from flask import Flask
from datetime import datetime
import platform
import os

app = Flask(__name__)

@app.route("/")
def home():
    date_rn = datetime.now().strftime("%H:%M:%S")
    os_info = platform.system()
    python_version = platform.python_version()
    
    return f"""
    <!DOCTYPE html>
    <html lang="en">
    <head>
        <meta charset="UTF-8">
        <title>Cloud Function Info</title>
        <style>
            body {{ font-family: 'Segoe UI', Tahoma, sans-serif; background: #1a1a1a; color: #fff; display: flex; justify-content: center; align-items: center; height: 100vh; margin: 0; }}
            .container {{ background: #2d2d2d; padding: 40px; border-radius: 15px; border-left: 5px solid #00cf7f; box-shadow: 0 10px 30px rgba(0,0,0,0.5); }}
            .data {{ color: #00cf7f; font-weight: bold; font-family: monospace; }}
            h1 {{ margin-top: 0; }}
        </style>
    </head>
    <body>
        <div class="container">
            <h1>Backend Status: OK</h1>
            <p>Time on server: <span class="data">{date_rn}</span></p>
            <p>Operating System: <span class="data">{os_info}</span></p>
            <p>Python Version: <span class="data">{python_version}</span></p>
        </div>
    </body>
    </html>
    """

if __name__ == "__main__":
    port = int(os.environ.get("PORT", 5000))
    app.run(host='0.0.0.0', port=port)