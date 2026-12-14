"""Serve the standalone predictor, without loading credentials or pickle data."""
from flask import Flask
app = Flask(__name__, static_folder="site", static_url_path="/assets")
@app.get("/")
def index():
    return app.send_static_file("index.html")
if __name__ == "__main__":
    app.run()
