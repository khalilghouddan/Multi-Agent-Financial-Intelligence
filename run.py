import os
import sys

# Ensure src is in path
sys.path.append(os.path.abspath(os.path.dirname(__file__)))

from src.web.app import app

if __name__ == '__main__':
    print("🚀 Starting FinSight AI...")
    print("👉 Open http://127.0.0.1:5000 in your browser")
    app.run(debug=True, port=5000)
