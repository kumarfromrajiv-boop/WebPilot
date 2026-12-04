import os
import secrets
import sqlite3
import uuid

import requests
from flask import Flask, Response, jsonify, request

from page import HTML

BASE_DIR = os.path.dirname(os.path.abspath(__file__))

app = Flask(__name__)

DB_PATH = os.environ.get("DB_PATH", os.path.join(BASE_DIR, "data.db"))
AICREDITS_KEY = os.environ.get("AICREDITS_API_KEY", "")
AICREDITS_URL = "https://api.aicredits.in/v1/chat/completions"

# क्रेडिट को 10 गुना करके पूरे अंकों (tenths) में रखते हैं, ताकि 0.1 जैसे हिसाब में गलती न हो।
# 10 tenths = 1 क्रेडिट
START_TENTHS = 5000      # नए यूज़र को 500 क्रेडिट
REFERRAL_TENTHS = 1000   # रेफर करने वाले को 100 क्रेडिट
MAX_HISTORY = 20

# key: अंदरूनी नाम | id: AICredits का मॉडल ID (aicredits.in/models पर देखें)
# cost_tenths: हर चैट पर कितना खर्च (10 = 1 क्रेडिट)
# reward_tenths: हर सफल चैट पर कितना मिलेगा (1 = 0.1 क्रेडिट)
MODELS = {
    "gpt-6-luna": {
        "name": "GPT-6 Luna",
        "provider": "OpenAI · ChatGPT",
        "id": "openai/gpt-6-luna",
        "cost_tenths": 10,
        "reward_tenths": 0,
    },
    "deepseek-v4.1-flash": {
        "name": "DeepSeek V4.1 Flash",
        "provider": "DeepSeek",
        "id": "deepseek/deepseek-v4.1-flash",
        "cost_tenths": 0,
        "reward_tenths": 1,
    },
}


def get_conn():
    conn = sqlite3.connect(DB_PATH)
    conn.row_factory = sqlite3.Row
    return conn


def init_db():
    conn = get_conn()
    conn.execute(
        """CREATE TABLE IF NOT EXISTS users (
            id TEXT PRIMARY KEY,
            code TEXT UNIQUE NOT NULL,
            tenths INTEGER NOT NULL,
            referred_by TEXT
        )"""
    )
    # पुराने डेटाबेस (credits कॉलम वाले) को नए रूप में बदलना
    cols = [r["name"] for r in conn.execute("PRAGMA table_info(users)")]
    if "tenths" not in cols:
        conn.execute("ALTER TABLE users ADD COLUMN tenths INTEGER NOT NULL DEFAULT 0")
        if "credits" in cols:
            conn.execute("UPDATE users SET tenths = credits * 10")
    conn.commit()
    conn.close()


init_db()


def show(tenths):
    """tenths को क्रेडिट में बदलना (जैसे 4991 -> 499.1)"""
    return round(tenths / 10, 1)


def models_public():
    return [
        {
            "key": k,
            "name": v["name"],
            "provider": v["provider"],
            "cost": show(v["cost_tenths"]),
            "reward": show(v["reward_tenths"]),
        }
        for k, v in MODELS.items()
    ]


@app.get("/")
def index():
    return Response(HTML, mimetype="text/html")


@app.post("/api/init")
def init_user():
    data = request.get_json(silent=True) or {}
    user_id = data.get("userId")
    ref = data.get("ref")

    conn = get_conn()
    try:
        user = None
        if user_id:
            user = conn.execute("SELECT * FROM users WHERE id = ?", (user_id,)).fetchone()

        if user is None:
            new_id = str(uuid.uuid4())
            code = secrets.token_hex(4)
            referrer = None
            if ref:
                referrer = conn.execute("SELECT * FROM users WHERE code = ?", (ref,)).fetchone()
            conn.execute(
                "INSERT INTO users (id, code, tenths, referred_by) VALUES (?, ?, ?, ?)",
                (new_id, code, START_TENTHS, referrer["code"] if referrer else None),
            )
            if referrer:
                conn.execute(
                    "UPDATE users SET tenths = tenths + ? WHERE id = ?",
                    (REFERRAL_TENTHS, referrer["id"]),
                )
            conn.commit()
            user = conn.execute("SELECT * FROM users WHERE id = ?", (new_id,)).fetchone()

        return jsonify(
            {
                "userId": user["id"],
                "code": user["code"],
                "credits": show(user["tenths"]),
                "models": models_public(),
            }
        )
    finally:
        conn.close()


@app.post("/api/chat")
def chat():
    data = request.get_json(silent=True) or {}
    user_id = data.get("userId")
    model_key = data.get("model")
    messages = data.get("messages")

    model = MODELS.get(model_key)
    if model is None or not isinstance(messages, list) or not user_id:
        return jsonify({"error": "गलत रिक्वेस्ट"}), 400

    clean = [
        {"role": m["role"], "content": str(m["content"])}
        for m in messages
        if isinstance(m, dict) and m.get("role") in ("user", "assistant") and m.get("content")
    ][-MAX_HISTORY:]
    if not clean or clean[-1]["role"] != "user":
        return jsonify({"error": "सवाल खाली है"}), 400

    cost = model["cost_tenths"]
    reward = model["reward_tenths"]

    conn = get_conn()
    try:
        user = conn.execute("SELECT * FROM users WHERE id = ?", (user_id,)).fetchone()
        if user is None:
            return jsonify({"error": "यूज़र नहीं मिला, पेज रीलोड करें"}), 404

        # खर्च वाले मॉडल (ChatGPT) पर पहले क्रेडिट काटना
        if cost > 0:
            cur = conn.execute(
                "UPDATE users SET tenths = tenths - ? WHERE id = ? AND tenths >= ?",
                (cost, user_id, cost),
            )
            conn.commit()
            if cur.rowcount == 0:
                return jsonify(
                    {"error": "क्रेडिट कम हैं! DeepSeek से चैट करके या रेफर करके और कमाएँ।"}
                ), 402

        try:
            r = requests.post(
                AICREDITS_URL,
                headers={
                    "Authorization": f"Bearer {AICREDITS_KEY}",
                    "Content-Type": "application/json",
                },
                json={"model": model["id"], "messages": clean},
                timeout=60,
            )
            body = r.json()
            if not r.ok:
                raise RuntimeError(body.get("error", {}).get("message", "AI से जवाब नहीं आया"))
            reply = body["choices"][0]["message"]["content"]
        except Exception as e:
            if cost > 0:  # जवाब न आए तो क्रेडिट वापस
                conn.execute("UPDATE users SET tenths = tenths + ? WHERE id = ?", (cost, user_id))
                conn.commit()
            return jsonify({"error": str(e)}), 502

        # सफल जवाब पर इनाम (DeepSeek: +0.1 क्रेडिट)
        if reward > 0:
            conn.execute("UPDATE users SET tenths = tenths + ? WHERE id = ?", (reward, user_id))
            conn.commit()

        tenths = conn.execute("SELECT tenths FROM users WHERE id = ?", (user_id,)).fetchone()["tenths"]
        return jsonify(
            {"reply": reply, "credits": show(tenths), "spent": show(cost), "earned": show(reward)}
        )
    finally:
        conn.close()


if __name__ == "__main__":
    app.run(port=int(os.environ.get("PORT", 3000)), debug=False)
