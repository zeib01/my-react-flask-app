import time
import os
from flask import Flask, jsonify, send_from_directory

app = Flask(__name__)


IMAGE_FOLDER = "/home/zeinep1/react-with-flask/api/images"


@app.route('/api/time')
def get_current_time():
    return {'time': time.time()}


@app.route("/api/images")
def list_photos():
    files = os.listdir(IMAGE_FOLDER)
    photos = [
        {
            "id": i,
            "url": f"http://127.0.0.1:5000/images/{f}"
        }
        for i, f in enumerate(files)
        if f.lower().endswith((".png", ".jpg", ".jpeg"))
    ]
    return jsonify(photos)


@app.route("/images/<filename>")
def get_photo(filename):
    return send_from_directory(IMAGE_FOLDER, filename)


if __name__ == "__main__":
    app.run(host="0.0.0.0", port=5000)
