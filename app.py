from flask import Flask, jsonify
import os

app = Flask(__name__)


@app.route("/")
def home():
    return """
    <html>
        <head>
            <title>Cloud CI/CD Application</title>
        </head>
        <body>
            <h1>Cloud Application Successfully Deployed!</h1>
            <p>CI/CD pipeline is working.</p>
        </body>
    </html>
    """


@app.route("/health")
def health():
    return jsonify({
        "status": "healthy",
        "application": "Cloud CI/CD Application"
    })


if __name__ == "__main__":
    port = int(os.environ.get("PORT", 5000))
    app.run(host="0.0.0.0", port=port)