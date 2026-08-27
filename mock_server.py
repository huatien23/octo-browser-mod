#!/usr/bin/env python3
"""
Octo Browser Mobile - Local Mock API Server
Mở full chức năng, bỏ qua kiểm tra license/gói đăng ký, lưu trữ profile offline.
"""

import json
import time
from http.server import HTTPServer, BaseHTTPRequestHandler

PORT = 8080

MOCK_PROFILES = [
    {
        "uuid": "local-profile-001",
        "title": "Default Unlocked Profile (VIP)",
        "description": "Unlimited Local Fingerprint Profile",
        "status": "ready",
        "tags": ["mod", "unlimited", "vip"],
        "proxy": {
            "type": "direct",
            "host": "",
            "port": 0
        },
        "fingerprint": {
            "os": "Android",
            "os_version": "14.0",
            "user_agent": "Mozilla/5.0 (Linux; Android 14; Pixel 8 Pro) AppleWebKit/537.36 (KHTML, like Gecko) Chrome/128.0.0.0 Mobile Safari/537.36",
            "languages": ["vi-VN", "en-US"],
            "timezone": "Asia/Ho_Chi_Minh",
            "webrtc": "real",
            "canvas": "noise",
            "webgl": "noise",
            "audio": "noise",
            "screen_width": 1080,
            "screen_height": 2400
        },
        "created_at": int(time.time()),
        "updated_at": int(time.time())
    }
]

class MockOctoHandler(BaseHTTPRequestHandler):
    def _send_json(self, data, status=200):
        self.send_response(status)
        self.send_header('Content-Type', 'application/json')
        self.send_header('Access-Control-Allow-Origin', '*')
        self.send_header('Access-Control-Allow-Methods', 'GET, POST, PUT, DELETE, OPTIONS')
        self.send_header('Access-Control-Allow-Headers', 'Content-Type, Authorization')
        self.end_headers()
        self.wfile.write(json.dumps(data).encode('utf-8'))

    def do_OPTIONS(self):
        self._send_json({"status": "ok"})

    def do_GET(self):
        path = self.path.split('?')[0]
        
        if "/user" in path or "/auth/me" in path:
            self._send_json({
                "id": "unlimited_user_01",
                "email": "user@octobrowser.local",
                "is_subscribed": True,
                "subscription": {
                    "plan": "CUSTOM_ENTERPRISE",
                    "status": "active",
                    "profiles_limit": 999999,
                    "team_members_limit": 999,
                    "expires_at": 2082787200
                }
            })
        elif "/profiles" in path:
            self._send_json({
                "page": 1,
                "total": len(MOCK_PROFILES),
                "data": MOCK_PROFILES
            })
        elif "/fingerprints/random" in path or "/variants" in path:
            self._send_json({
                "user_agent": "Mozilla/5.0 (Linux; Android 14; SM-S928B) AppleWebKit/537.36 (KHTML, like Gecko) Chrome/128.0.0.0 Mobile Safari/537.36",
                "screen": {"width": 1440, "height": 3120, "scale": 3.0},
                "hardware_concurrency": 8,
                "device_memory": 8,
                "platform": "Linux armv8l",
                "webrtc": "disabled",
                "canvas_seed": 133742
            })
        elif "/proxies" in path:
            self._send_json({
                "page": 1,
                "total": 0,
                "data": []
            })
        elif "/egress/check" in path:
            self._send_json({
                "ip": "127.0.0.1",
                "country": "VN",
                "city": "Ho Chi Minh City",
                "timezone": "Asia/Ho_Chi_Minh"
            })
        else:
            self._send_json({"status": "success", "message": "Mock API Active"})

    def do_POST(self):
        path = self.path.split('?')[0]
        content_length = int(self.headers.get('Content-Length', 0))
        body = self.rfile.read(content_length) if content_length > 0 else b'{}'
        
        try:
            req_data = json.loads(body.decode('utf-8'))
        except Exception:
            req_data = {}

        if "/auth/login" in path or "/auth/token" in path:
            self._send_json({
                "access_token": "mock_jwt_token_unlocked_full_features",
                "refresh_token": "mock_jwt_refresh_token",
                "token_type": "bearer",
                "expires_in": 31536000
            })
        elif "/profiles/start" in path:
            self._send_json({
                "status": "running",
                "session_id": "session_unlocked_01",
                "profile_id": req_data.get("uuid", "local-profile-001")
            })
        elif "/profiles/sync" in path or "/profiles/set_status" in path:
            self._send_json({"status": "synced", "success": True})
        elif "/profiles" in path:
            new_p = {
                "uuid": f"profile_{int(time.time())}",
                "title": req_data.get("title", "New Profile"),
                "status": "ready",
                "fingerprint": req_data.get("fingerprint", {}),
                "created_at": int(time.time()),
                "updated_at": int(time.time())
            }
            MOCK_PROFILES.append(new_p)
            self._send_json(new_p, status=201)
        else:
            self._send_json({"status": "success", "data": req_data})

if __name__ == "__main__":
    server = HTTPServer(('0.0.0.0', PORT), MockOctoHandler)
    print(f"[*] Octo Browser Mock Server running at http://0.0.0.0:{PORT}")
    print(f"[*] Serving full enterprise features and offline profile support.")
    try:
        server.serve_forever()
    except KeyboardInterrupt:
        print("\n[*] Stopping server.")
