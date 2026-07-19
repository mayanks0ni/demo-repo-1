from flask import Flask, request
import requests
import urllib3

app = Flask(__name__)

@app.route("/")
def hello():
    # Intentionally basic route to show the app runs
    return "Hello, World! (Demo Python App)"

@app.route("/fetch")
def fetch():
    # Uses requests which uses urllib3
    url = request.args.get("url", "http://example.com")
    try:
        response = requests.get(url, timeout=5)
        return f"Fetched {len(response.text)} bytes from {url}"
    except Exception as e:
        return f"Error fetching: {str(e)}"

if __name__ == "__main__":
    app.run(debug=True, port=5000)
