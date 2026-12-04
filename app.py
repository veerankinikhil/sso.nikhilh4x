import os
import requests
from flask import Flask, Response, jsonify, request, send_from_directory

BASE_DIR = os.path.dirname(os.path.abspath(__file__))

app = Flask(__name__)

ROUTE_MAP = {
    "health": "/health",
    "captcha/challenge": "/captcha/challenge",
    "captcha/verify": "/captcha/verify",
    "send-otp": "/api/public/send-otp",
}


def get_backend_url():
    """Return the configured upstream backend URL from environment variables."""
    return os.environ.get("BACKEND_URL", "").strip().rstrip("/")


def forward_request(upstream_path):
    """Forward an API request to the configured upstream backend server."""
    backend = get_backend_url()
    if not backend:
        return jsonify({"ok": False, "error": "Upstream backend is not configured."}), 503

    target_url = f"{backend}{upstream_path}"
    headers = {}
    if request.is_json:
        headers["Content-Type"] = "application/json"
    forwarded_for = request.headers.get("X-Forwarded-For") or request.remote_addr
    if forwarded_for:
        headers["X-Forwarded-For"] = forwarded_for

    try:
        resp = requests.request(
            method=request.method,
            url=target_url,
            headers=headers,
            data=request.get_data() if request.method != "GET" else None,
            timeout=15,
        )
        content_type = resp.headers.get("Content-Type", "application/json")
        return Response(resp.content, status=resp.status_code, content_type=content_type)
    except requests.RequestException:
        return jsonify({"ok": False, "error": "Unable to reach upstream backend."}), 502


@app.route("/")
def home():
    """Serve the NIKHILH4X SSO OTP console page."""
    return send_from_directory(BASE_DIR, "index.html")


@app.route("/logo.svg")
def logo():
    """Serve the local logo SVG asset."""
    return send_from_directory(BASE_DIR, "logo.svg")


@app.route("/api/health", methods=["GET"])
def api_health():
    return forward_request(ROUTE_MAP["health"])


@app.route("/api/captcha/challenge", methods=["GET"])
def api_captcha_challenge():
    return forward_request(ROUTE_MAP["captcha/challenge"])


@app.route("/api/captcha/verify", methods=["POST"])
def api_captcha_verify():
    return forward_request(ROUTE_MAP["captcha/verify"])


@app.route("/api/send-otp", methods=["POST"])
def api_send_otp():
    return forward_request(ROUTE_MAP["send-otp"])


if __name__ == "__main__":
    port = int(os.environ.get("PORT", 5000))
    app.run(host="0.0.0.0", port=port, debug=False)
