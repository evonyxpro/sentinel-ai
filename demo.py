"""Local research dashboard for Sentinel AI."""
from http.server import BaseHTTPRequestHandler, HTTPServer
import json
from experiment import experiment
PAGE = """<!doctype html><html><meta charset="utf-8"><meta name="viewport" content="width=device-width"><title>Sentinel AI</title><style>body{font:16px system-ui;background:#101827;color:#e9eef7;max-width:900px;margin:40px auto;padding:20px}button{padding:12px;border:0;border-radius:8px;cursor:pointer}section{background:#202c40;padding:20px;margin:16px 0;border-radius:12px}dt{color:#b7c7df}dd{font-size:24px;margin:4px 0 16px}</style><h1>Sentinel AI</h1><p>Reproducible synthetic research experiment</p><button id="run">Run experiment</button><main id="out" aria-live="polite"></main><script>document.getElementById('run').onclick=async()=>{const out=document.getElementById('out');out.textContent='Running…';try{const r=await fetch('/results');if(!r.ok)throw Error('Experiment failed');const data=await r.json();out.replaceChildren();for(const [name,metrics] of Object.entries(data)){const s=document.createElement('section');const h=document.createElement('h2');h.textContent=name.replaceAll('_',' ');s.append(h);const dl=document.createElement('dl');for(const [k,v] of Object.entries(metrics)){const dt=document.createElement('dt'),dd=document.createElement('dd');dt.textContent=k.replaceAll('_',' ');dd.textContent=v.toFixed(4);dl.append(dt,dd)}s.append(dl);out.append(s)}}catch(e){out.textContent=e.message}};</script></html>"""
class Handler(BaseHTTPRequestHandler):
    def do_GET(self):
        if self.path == '/':
            body=PAGE.encode(); kind='text/html; charset=utf-8'
        elif self.path == '/results':
            body=json.dumps(experiment()).encode(); kind='application/json'
        else:
            self.send_error(404); return
        self.send_response(200); self.send_header('Content-Type',kind); self.send_header('Content-Length',str(len(body))); self.end_headers(); self.wfile.write(body)
if __name__=='__main__':
    print('Open http://localhost:8000')
    HTTPServer(('127.0.0.1',8000),Handler).serve_forever()
