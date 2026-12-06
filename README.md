# Много денег — исследовательский AI-агент

Scheduled research: OpenAI proposes one legal income idea, Claude audits it, Telegram receives the report. No trades or purchases. Stateless prototype: no browsing, persistent memory or validated market data yet.

## Render cron configuration

- Runtime: Python
- Build: `pip install -r requirements.txt`
- Start: `python agent.py`
- Schedule: `0 7 * * *` (daily, 07:00 UTC)
- Environment secrets (Render only): `OPENAI_API_KEY`, `ANTHROPIC_API_KEY`, `TELEGRAM_BOT_TOKEN`, `TELEGRAM_CHAT_ID`

Never put keys into GitHub. Render cron and API calls can incur charges. Obtain explicit approval before deployment.
