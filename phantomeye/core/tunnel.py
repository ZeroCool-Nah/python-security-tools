import subprocess
import time
import re
from rich.console import Console

console = Console()

def start_tunnel(method: str, port: int) -> str | None:
    method = method.lower()
    if method == "ngrok":
        return _ngrok(port)
    elif method == "cloudflared":
        return _cloudflared(port)
    elif method == "localtunnel":
        return _localtunnel(port)
    return None

def _ngrok(port: int) -> str | None:
    try:
        from pyngrok import ngrok
        tunnel = ngrok.connect(port, "http")
        return tunnel.public_url
    except Exception as e:
        console.print(f"[red]ngrok failed: {e}[/]")
        return None

def _cloudflared(port: int) -> str | None:
    try:
        proc = subprocess.Popen(
            ["cloudflared", "tunnel", "--url", f"http://localhost:{port}"],
            stdout=subprocess.PIPE,
            stderr=subprocess.STDOUT,
            text=True
        )
        for _ in range(40):
            line = proc.stdout.readline()
            if not line:
                time.sleep(0.25)
                continue
            match = re.search(r"https://[a-z0-9-]+\.trycloudflare\.com", line)
            if match:
                return match.group(0)
        return None
    except FileNotFoundError:
        console.print("[red]cloudflared binary not found[/]")
        return None

def _localtunnel(port: int) -> str | None:
    try:
        proc = subprocess.Popen(
            ["lt", "--port", str(port)],
            stdout=subprocess.PIPE,
            stderr=subprocess.STDOUT,
            text=True
        )
        line = proc.stdout.readline()
        match = re.search(r"https://[a-z0-9-]+\.loca\.lt", line)
        return match.group(0) if match else None
    except FileNotFoundError:
        console.print("[red]localtunnel (lt) not found — npm i -g localtunnel[/]")
        return None
