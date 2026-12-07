# PhantomEye

Modern phishing framework for red team operations and authorized security testing.

Clean CLI, modular templates, live dashboard, webhook notifications, and multiple tunneling options.

---

## Features

- High-quality login page templates (Discord, Facebook, LinkedIn, Instagram, Gmail, Netflix, etc.)
- Live web dashboard with auto-refresh
- Telegram & Discord webhook support
- Multiple tunnels: ngrok, cloudflared, localtunnel
- Structured JSONL logging
- Clean Python 3 + Flask architecture
- Easy to add new templates

---

## Requirements

- Python 3.10+
- Kali Linux / Debian / Ubuntu recommended
- `pip`

Optional tunnels:
- ngrok
- cloudflared
- localtunnel (`npm i -g localtunnel`)

---

## Installation

```bash
git clone https://github.com/yourusername/phantomeye.git
cd phantomeye
pip install -r requirements.txt --break-system-packages
