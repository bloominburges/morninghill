"""Send one approved public brief from UTF-8 stdin. Print one JSON response."""
import http.client
import json
import os
import re
import sys

MAX_BRIEF = 16_384
MAX_RESPONSE = 262_144


def request(model, key, brief):
    body = json.dumps({
        "contents": [{"role": "user", "parts": [{"text": brief}]}],
        "generationConfig": {"candidateCount": 1, "maxOutputTokens": 4096},
    }).encode()
    # Direct HTTPS connection. Never forward credentials on a redirect.
    conn = http.client.HTTPSConnection("generativelanguage.googleapis.com", timeout=60)
    try:
        conn.request("POST", f"/v1beta/models/{model}:generateContent", body,
                     {"Content-Type": "application/json", "x-goog-api-key": key})
        with conn.getresponse() as response:
            if response.status != 200:
                raise SystemExit(f"Gemini returned HTTP {response.status}.")
            size = response.length
            raw = response.read(MAX_RESPONSE + 1)
            if len(raw) > MAX_RESPONSE or (size is not None and len(raw) != size):
                raise SystemExit("Oversized or incomplete response.")
            return json.loads(raw.decode("utf-8"))
    finally:
        conn.close()


def extract(data):
    feedback = data.get("promptFeedback", {})
    if "error" in data or feedback.get("blockReason"):
        raise SystemExit("Gemini declined the request.")
    candidate, = data["candidates"]
    if candidate.get("finishReason") != "STOP" or any(
        rating.get("blocked") for item in (feedback, candidate)
        for rating in item.get("safetyRatings", [])
    ):
        raise SystemExit("Blocked or incomplete answer.")
    parts = candidate["content"]["parts"]
    text = "".join(p["text"] for p in parts if p.get("thought", False) is False)
    if not text.strip():
        raise SystemExit("No visible answer.")
    result = {"text": text}
    for field in ("modelVersion", "responseId"):
        if isinstance(data.get(field), str) and data[field]:
            result[field] = data[field]
    return result


def main():
    # Never echo unexpected arguments, exception details, headers or error bodies.
    if (len(sys.argv) != 3 or sys.argv[1] != "--model"
            or not re.fullmatch(r"gemini-[a-z0-9]+(?:[.-][a-z0-9]+)*", sys.argv[2])
            or len(sys.argv[2]) > 64):
        raise SystemExit("Usage: python3 gemini.py --model gemini-MODEL < public-brief.txt")
    key = os.environ.get("GEMINI_API_KEY", "")
    if not re.fullmatch(r"[!-~]{1,512}", key):
        raise SystemExit("Missing or invalid GEMINI_API_KEY.")
    raw = sys.stdin.buffer.read(MAX_BRIEF + 1)
    if not raw.strip() or len(raw) > MAX_BRIEF:
        raise SystemExit("Supply a public brief of 1 to 16384 UTF-8 bytes.")
    brief = raw.decode("utf-8")
    if not brief.strip() or key in brief:
        raise SystemExit("Invalid brief.")
    result = extract(request(sys.argv[2], key, brief))
    if any(key in value for value in result.values()):
        raise SystemExit("Unsafe response.")
    print(json.dumps(result))


if __name__ == "__main__":
    try:
        main()
    except (OSError, http.client.HTTPException, ValueError, KeyError,
            TypeError, AttributeError, RecursionError):
        raise SystemExit("Connection failure or invalid Gemini response.") from None
