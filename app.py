from flask import Flask, jsonify, render_template, request

from bmi import InputError, hitung

app = Flask(__name__)


@app.route("/")
def index():
    return render_template("index.html")


@app.route("/api/hitung", methods=["POST"])
def api_hitung():
    data = request.get_json(silent=True) or {}
    try:
        hasil = hitung(data.get("nama"), data.get("bb"), data.get("tb"))
    except InputError as e:
        return jsonify(ok=False, pesan=e.pesan, field=e.field), 400
    return jsonify(ok=True, **hasil)


if __name__ == "__main__":
    app.run(debug=True, port=8080)
