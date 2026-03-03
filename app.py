from flask import Flask, redirect, request, session, jsonify, render_template
from flask_cors import CORS
from datetime import datetime
import os
app = Flask(__name__)
app.secret_key = "super_secret_key_123"  # change if needed
CORS(app)
# ---------------------------------------
#  STATIC FILE HANDLING (CSS/JS)
# ---------------------------------------
@app.route("/static/<path:path>")
def static_files(path):
    return app.send_static_file(path)


if __name__ == "__main__":
    app.run(debug=True)
