from flask import Flask
import logging

app = Flask(__name__)

# Basic logging for Loki to pick up later
logging.basicConfig(level=logging.INFO)

@app.route('/')
def hello():
    app.logger.info("Main page accessed")
    return "DevOps Pipeline is Working!"

if __name__ == '__main__':
    app.run(host='0.0.0.0', port=5000)