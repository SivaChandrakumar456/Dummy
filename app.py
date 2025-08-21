import os
from typing import List, Dict, Any

from flask import Flask, jsonify, render_template, request
from dotenv import load_dotenv


def create_app() -> Flask:
	load_dotenv()
	app = Flask(__name__, template_folder="templates", static_folder="static")

	@app.get("/")
	def index():
		return render_template("index.html")

	@app.post("/api/chat")
	def api_chat():
		payload = request.get_json(silent=True) or {}
		message = (payload.get("message") or "").strip()
		history = payload.get("history") or []

		if not message:
			return jsonify({"error": "Missing 'message'"}), 400

		try:
			reply_text = generate_assistant_reply(history=history, user_message=message)
			return jsonify({"reply": reply_text})
		except Exception as exc:
			return jsonify({"error": str(exc)}), 500

	return app


def normalize_history(messages: List[Dict[str, Any]]) -> List[Dict[str, str]]:
	normalized: List[Dict[str, str]] = []
	for item in messages:
		role = str(item.get("role") or "").strip()
		content = str(item.get("content") or "").strip()
		if role in {"system", "user", "assistant"} and content:
			normalized.append({"role": role, "content": content})
	return normalized


def simple_rule_based_reply(user_message: str, history: List[Dict[str, str]]) -> str:
	lower_message = user_message.lower()
	if any(greet in lower_message for greet in ["hello", "hi", "hey"]):
		return "Hello! How can I help you today?"
	if "thank" in lower_message:
		return "You're welcome!"
	if "your name" in lower_message:
		return "I'm a simple chat bot here to help."
	return f"You said: {user_message}"


def generate_assistant_reply(history: List[Dict[str, Any]], user_message: str) -> str:
	api_key = os.getenv("OPENAI_API_KEY")
	# If OpenAI API key is present, attempt to use OpenAI; otherwise, fallback.
	if not api_key:
		return simple_rule_based_reply(user_message=user_message, history=normalize_history(history))

	try:
		# Lazy import to avoid requiring openai when not used
		from openai import OpenAI
		client = OpenAI(api_key=api_key)

		messages: List[Dict[str, str]] = []
		# Add a light system prompt to guide behavior
		messages.append({
			"role": "system",
			"content": "You are a concise, helpful chat assistant. Keep replies short and clear.",
		})
		messages.extend(normalize_history(history))
		messages.append({"role": "user", "content": user_message})

		response = client.chat.completions.create(
			model="gpt-4o-mini",
			messages=messages,
			temperature=0.6,
		)
		return (response.choices[0].message.content or "").strip()
	except Exception:
		# On any error, gracefully fallback
		return simple_rule_based_reply(user_message=user_message, history=normalize_history(history))


if __name__ == "__main__":
	app = create_app()
	# Bind to 0.0.0.0 to allow access from containers/remote
	app.run(host="0.0.0.0", port=5000, debug=False)

