#!/usr/bin/env python3
"""
V15 认知常驻服务 — 让认知核心常驻内存，避免每条消息 spawn 一个 python3 进程。

用法:
  python3 scripts/v15/cognitive-server-v15.py [--port 19091]

接口:
  GET  /health            -> {"ok": true, "service": "v15-cognitive"}
  POST /analyze {"text": "..."} -> cognitive-core analyze_only() 的结果 JSON

设计约束:
  - 只绑 127.0.0.1，不对外暴露
  - 纯标准库，无第三方依赖
  - 分析失败返回 ok=false，调用方（hook）开放失败
"""
from __future__ import annotations

import argparse
import importlib.util
import json
import os
import sys
from http.server import BaseHTTPRequestHandler, ThreadingHTTPServer
from pathlib import Path

HERE = Path(__file__).resolve().parent
CORE_PATH = HERE / "cognitive-core-v15.py"


def _load_core():
    spec = importlib.util.spec_from_file_location("cognitive_core_v15", CORE_PATH)
    mod = importlib.util.module_from_spec(spec)
    sys.modules["cognitive_core_v15"] = mod
    spec.loader.exec_module(mod)
    return mod


CORE = _load_core()


class Handler(BaseHTTPRequestHandler):
    def log_message(self, *args):  # 静默日志，避免刷屏
        pass

    def _send_json(self, code: int, payload: dict):
        body = json.dumps(payload, ensure_ascii=False).encode("utf-8")
        self.send_response(code)
        self.send_header("Content-Type", "application/json; charset=utf-8")
        self.send_header("Content-Length", str(len(body)))
        self.end_headers()
        self.wfile.write(body)

    def do_GET(self):
        if self.path == "/health":
            self._send_json(200, {"ok": True, "service": "v15-cognitive"})
        else:
            self._send_json(404, {"ok": False, "error": "not found"})

    def do_POST(self):
        if self.path != "/analyze":
            self._send_json(404, {"ok": False, "error": "not found"})
            return
        try:
            length = int(self.headers.get("Content-Length") or 0)
            raw = self.rfile.read(min(length, 64_000)) if length > 0 else b""
            payload = json.loads(raw.decode("utf-8") or "{}")
            text = str(payload.get("text", ""))[:4000]
            result = CORE.analyze_only(text)
            self._send_json(200, result)
        except Exception as e:
            self._send_json(200, {"ok": False, "context": "", "error": str(e)[:200]})


def main():
    parser = argparse.ArgumentParser()
    parser.add_argument("--port", type=int, default=int(os.environ.get("V15_COGNITIVE_PORT", "19091")))
    args = parser.parse_args()
    server = ThreadingHTTPServer(("127.0.0.1", args.port), Handler)
    print(f"[v15-cognitive] listening on 127.0.0.1:{args.port}", flush=True)
    try:
        server.serve_forever()
    except KeyboardInterrupt:
        pass


if __name__ == "__main__":
    main()
