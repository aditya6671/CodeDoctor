import os
from flask import Flask, render_template, request, jsonify
from ai import debug_code

app = Flask(__name__)


@app.route("/")
def home():
    return render_template("index.html")


@app.route("/debug", methods=["POST"])
def debug():
    data = request.get_json(silent=True) or {}

    language = data.get("language")
    code = data.get("code")

    if not language or not code:
        return jsonify({
            "error": "Please enter a language and code."
        }), 400

    try:
        result = debug_code(language, code)

        return jsonify({
            "result": result
        })

    except Exception as e:
        return jsonify({
            "error": str(e)
        }), 500


if __name__ == "__main__":
    port = int(os.environ.get("PORT", 5000))
    debug = os.environ.get("FLASK_DEBUG", "false").lower() == "true"
    app.run(
        host="0.0.0.0",
        port=port,
        debug=debug
    )