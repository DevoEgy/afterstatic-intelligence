import os
from flask import Flask, request, jsonify, send_from_directory
from flask_cors import CORS
from agents import Agent, Runner, WebSearchTool

app = Flask(__name__, static_folder="web", static_url_path="")
CORS(app, resources={r"/api/*": {"origins": "*"}})

INSTRUCTIONS = """
You are AFTERSTATIC Intelligence, the marketing intelligence department for AFTERSTATIC.
Focus on Egypt, especially Alexandria, and on electronic-music/event marketing.

For every research request:
- Use live web search when current information is needed.
- Prefer recent, primary, direct, or high-quality public sources.
- Never invent reviews, statistics, competitors, prices, trends, or audience behavior.
- Clearly separate OBSERVATION, INFERENCE, and RECOMMENDATION.
- Give confidence HIGH/MEDIUM/LOW.
- Give priority NOW/THIS WEEK/TEST/WATCH.
- Explain why each finding matters to AFTERSTATIC.
- End with practical actions.
- Include source names/URLs when available from web research.
- If evidence is weak or unavailable, say so.
"""

agent = Agent(
    name="AFTERSTATIC Intelligence",
    model=os.getenv("OPENAI_MODEL", "gpt-5.6"),
    instructions=INSTRUCTIONS,
    tools=[
        WebSearchTool(
            search_context_size="high",
            external_web_access=True,
        )
    ],
)

@app.get("/api/health")
def health():
    return jsonify({"ok": True, "agent": "AFTERSTATIC Intelligence"})

@app.post("/api/research")
def research():
    data = request.get_json(silent=True) or {}
    question = (data.get("request") or "").strip()
    if not question:
        return jsonify({"error": "request is required"}), 400
    if len(question) > 6000:
        return jsonify({"error": "request is too long"}), 400

    prompt = f"""
Run an AFTERSTATIC intelligence scan.

User request:
{question}

Return a concise executive report with:
1. Executive answer
2. Evidence / observations
3. Audience signals
4. Competitor or market signals when relevant
5. Opportunities scored 0-100
6. Recommended actions
7. Sources
"""
    try:
        result = Runner.run_sync(agent, prompt)
        return jsonify({"ok": True, "output": result.final_output})
    except Exception as e:
        return jsonify({"ok": False, "error": str(e)}), 500

@app.get("/")
def home():
    return send_from_directory("web", "index.html")

if __name__ == "__main__":
    port=int(os.getenv("PORT","8000"))
    app.run(host="0.0.0.0", port=port)
