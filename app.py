from flask import Flask, Response
from prometheus_client import Counter, generate_latest, CONTENT_TYPE_LATEST
import random

# Create Flask app
app = Flask(__name__)

# Define a Counter metric
# name: myapp_request_count
# help: explanation about what this metric measures
# label: endpoint (so we can know which endpoint triggered it)
REQUEST_COUNT = Counter('myapp_request_count', 'Total number of requests', ['endpoint'])

@app.route('/')
def home():
    # Increment metric each time endpoint is called
    REQUEST_COUNT.labels(endpoint='/').inc()
    html_content = """
    <html>
        <head>
            <title>Prometheus Monitoring</title>
            <style>
                body {
                    background-color: #1E90FF; /* blue background */
                    color: white;
                    font-family: Arial, sans-serif;
                    text-align: center;
                    margin-top: 200px;
                }
                h1 {
                    font-size: 2.5em;
                    font-weight: bold;
                }
            </style>
        </head>
        <body>
            <h1>Welcome to Prometheus Monitoring</h1>
        </body>
    </html>
    """
    return Response(html_content, mimetype='text/html')

@app.route('/data')
def data():
    REQUEST_COUNT.labels(endpoint='/data').inc()
    value = random.randint(1, 100)
    return Response(f"random_value: {value}", mimetype='text/plain')

@app.route('/metrics')
def metrics():
    # Default prometheus endpoint
    return generate_latest(), 200, {'Content-Type': CONTENT_TYPE_LATEST}

if __name__ == "__main__":
    app.run(host="0.0.0.0", port=5000)

