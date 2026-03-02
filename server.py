from flask import Flask, send_file, jsonify, render_template
import hashlib

app = Flask(__name__)

APK_NAME = "Crefisa.apk"
EXPECTED = "ea324111575c8605b64ab35034da822e0e043eaecdcbf3e5665e3ce7453dd7b7"

def sha256_file(path):
    h = hashlib.sha256()
    with open(path, "rb") as f:
        for chunk in iter(lambda: f.read(4096), b""):
            h.update(chunk)
    return h.hexdigest()

@app.route("/download")
def download():
    return send_file(APK_NAME, as_attachment=True)

@app.route("/install")
def install():
    return download()

@app.route("/verify")
def verify():
    current = sha256_file(APK_NAME)
    return jsonify({
        "valid": current == EXPECTED,
        "sha256": current
    })

@app.route("/warning")
def warn():
    return render_template("warning.html")

if __name__ == "__main__":
    app.run(debug=True)