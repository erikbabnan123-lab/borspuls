from flask import Flask, request, jsonify
from main import analyze_symbol

app = Flask(__name__)


@app.route("/api/analyze", methods=["POST"])
def analyze():

    data = request.get_json()

    if not data:
        return jsonify({
            "success": False,
            "error": "Ingen data skickades."
        }), 400

    symbol = data.get("symbol")

    if not symbol:
        return jsonify({
            "success": False,
            "error": "Ingen aktiesymbol skickades."
        }), 400

    try:

        result = analyze_symbol(symbol)

        return jsonify(result)

    except Exception as e:

        return jsonify({
            "success": False,
            "error": str(e)
        }), 500


@app.route("/api/health", methods=["GET"])
def health():

    return jsonify({
        "success": True,
        "message": "Börspuls API fungerar."
    })


if __name__ == "__main__":

    app.run(
        host="0.0.0.0",
        port=5001,
        debug=True
    )