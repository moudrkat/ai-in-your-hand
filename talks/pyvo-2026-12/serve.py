#!/usr/bin/env python3
"""Prezentace + Franta naživo. Místo `python3 -m http.server 8899` spusť v talks/pyvo-2026-12/:

    python3 serve.py            # http://localhost:8899/index.html

Kromě souborů decku odpovídá na /franta: přepošle, co autíčko právě napsalo (http://192.168.4.1/state,
jeho vlastní wifi). Deck to každých 0,7 s čte a když Franta napíše nový program, ukáže na slidu na pár
vteřin jeho displej, text a kód. Notebook musí být na Frantově wifi (bez internetu; deck internet nepotřebuje).
Bez autíčka /franta vrací 503 a deck nic neukazuje. Jiná adresa: FRANTA=http://… python3 serve.py
"""
import http.server
import os
import urllib.request

CAR = os.environ.get("FRANTA", "http://192.168.4.1") + "/state"
PORT = int(os.environ.get("PORT", "8899"))


class H(http.server.SimpleHTTPRequestHandler):
    def do_GET(self):
        if self.path.split("?")[0] != "/franta":
            return super().do_GET()
        try:
            body = urllib.request.urlopen(CAR, timeout=0.6).read()
            self.send_response(200)
            self.send_header("Content-Type", "application/json")
        except Exception:
            body = b"{}"
            self.send_response(503)
        self.end_headers()
        self.wfile.write(body)

    def end_headers(self):
        # prohlížeč si deck nesmí pamatovat, jinak po úpravě ukazuje starou verzi
        self.send_header("Cache-Control", "no-store")
        super().end_headers()

    def log_message(self, *a):
        pass


os.chdir(os.path.dirname(os.path.abspath(__file__)))
print(f"deck: http://localhost:{PORT}/index.html   Franta: {CAR}")
http.server.ThreadingHTTPServer(("", PORT), H).serve_forever()
