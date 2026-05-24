"""Flask app for Market Researcher."""
import asyncio
from flask import Flask, request, jsonify, render_template
from core.engine import MarketResearchEngine
from utils.helpers import validate_research_data

app = Flask(__name__, template_folder="templates")
engine = MarketResearchEngine()

@app.route("/")
def index():
    return render_template("index.html")

@app.route("/api/research", methods=["POST"])
def research():
    data = request.get_json()
    is_valid, error = validate_research_data(data)
    if not is_valid:
        return jsonify({"error": error}), 400
    loop = asyncio.new_event_loop()
    try:
        result = loop.run_until_complete(engine.process(data))
        return jsonify(result)
    finally:
        loop.close()

@app.route("/api/health", methods=["GET"])
def health():
    return jsonify({"status": "healthy", "service": "mimo-market-researcher"})

if __name__ == "__main__":
    app.run(debug=True, host="0.0.0.0", port=5000)
