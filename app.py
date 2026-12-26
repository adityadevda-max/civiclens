"""CivicLens: keyword + profile matching over a local dataset. Nothing is stored."""
import json, re
from pathlib import Path
from flask import Flask, jsonify, request

app = Flask(__name__)
SCHEMES = json.loads(Path(__file__).with_name("schemes.json").read_text())
ROLES = {"student": "student college btech scholarship study", "farmer": "farmer farm kisan crop",
         "vendor": "vendor hawker stall", "artisan": "artisan carpenter tailor potter craft",
         "worker": "worker labour job"}

def match(data):
    words = set(re.findall(r"[a-z]+", str(data.get("text", "")).lower()))
    words |= {w[:-1] for w in words if w.endswith("s")}
    role = data.get("role") or next((r for r, k in ROLES.items() if words & set(k.split())), None)
    age, income, state = data.get("age"), data.get("income"), data.get("state")
    results = []
    for s in SCHEMES:
        hits = words & set(s["keys"])
        if (s["state"] and state and state != s["state"]) or (role and role not in s["roles"]):
            continue
        score = len(hits) * 3 + (2 if role else 0)
        if not score:
            continue
        flags = []
        if age and s["age"]:  # age is a [low, high] band
            low, high = map(int, age.split("-"))
            if high < s["age"][0] or low > s["age"][1]:
                flags.append("Your age group appears to be outside the age limit.")
        if income and s["max_income"] and int(income) > s["max_income"]:
            flags.append("Your income range appears to be above the limit.")
        if s["state"] and not state:
            flags.append("Only for residents of " + s["state"] + ".")
        score -= 10 * len(flags)
        results.append({**s, "flags": flags, "score": score + bool(s["checked_on"])})
    results.sort(key=lambda r: -r["score"])
    ask = [k for k, v in {"role": role, "state": state, "age": age, "income": income}.items() if not v]
    return {"results": results, "ask": ask}

@app.get("/")
def home():
    return app.send_static_file("index.html")

@app.post("/api/match")
def api_match():
    return jsonify(match(request.get_json(silent=True) or {}))

if __name__ == "__main__":
    app.run()
