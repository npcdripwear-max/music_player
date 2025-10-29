from flask import Flask, render_template, jsonify
import os

app = Flask(__name__, static_folder="static", template_folder="templates")

MUSIC_DIR = os.path.join(app.static_folder, "music")

def get_songs():
    songs = []
    for f in sorted(os.listdir(MUSIC_DIR)):
        if f.lower().endswith(('.mp3', '.wav', '.ogg', '.m4a')):
            songs.append({"title": f, "url": f"/static/music/{f}"})
    return songs

@app.route("/")
def index():
    return render_template("index.html")

@app.route("/api/playlist")
def playlist():
    return jsonify(get_songs())

if __name__ == "__main__":
    app.run(host="0.0.0.0", port=5000)