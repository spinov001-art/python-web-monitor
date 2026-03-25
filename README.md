# 🔍 Python Web Monitor

Track changes on any website. Get instant Telegram alerts when something changes.

**No paid APIs. No databases. Pure Python.**

## Quick Start

```bash
pip install requests
python monitor.py
```

## Features

- Monitor unlimited URLs
- Telegram notifications on change
- Simple hash-based change detection
- Cron-friendly — runs as a one-shot script
- Cache system — no database needed

## Setup

1. Edit `URLS` list in `monitor.py`
2. Set `TELEGRAM_BOT_TOKEN` and `TELEGRAM_CHAT_ID` (optional — works without Telegram too)
3. Add to cron: `*/30 * * * * cd /path && python monitor.py`

## Use Cases

- Price monitoring on competitor websites
- Job listing changes
- News page updates
- GitHub trending changes
- Government/regulatory page updates
- Product availability alerts

## Related

- [build-job-alert-bot](https://github.com/spinov001-art/build-job-alert-bot) — Job alerts via Telegram
- [build-price-tracker](https://github.com/spinov001-art/build-price-tracker) — Crypto price alerts
- [awesome-python-automation-2026](https://github.com/spinov001-art/awesome-python-automation-2026) — Automation tools list

## License

MIT
