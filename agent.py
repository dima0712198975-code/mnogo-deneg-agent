"""Research-only scheduled OpenAI + Claude agent; no money movements."""
import datetime
import os
import requests
from openai import OpenAI
from anthropic import Anthropic

MISSION = ("Research legal income opportunities across all sectors, not just crypto. "
           "Prioritize cheap validation, realistic demand, upfront and monthly costs, "
           "net profit scenarios, payback, risk, and automation. Clearly flag guesses. "
           "Never trade, spend money, transfer funds, or promise guaranteed profit.")


def main():
    date = datetime.datetime.now(datetime.timezone.utc).date().isoformat()
    openai = OpenAI(api_key=os.environ["OPENAI_API_KEY"])
    claude = Anthropic(api_key=os.environ["ANTHROPIC_API_KEY"])
    proposal = openai.chat.completions.create(
        model=os.getenv("OPENAI_MODEL", "gpt-4.1-mini"),
        messages=[{"role": "system", "content": MISSION},
                  {"role": "user", "content": f"Date: {date}. In Russian, propose ONE specific legal business opportunity, with demand test, startup and monthly costs, conservative/base/optimistic NET profit, payback, risks and automation. Clearly mark unverified assumptions. 250-350 words."}],
        max_tokens=1200,
    ).choices[0].message.content or ""
    review = claude.messages.create(
        model=os.getenv("CLAUDE_MODEL", "claude-haiku-4-5-20251001"),
        system=MISSION + " Act as an independent skeptical auditor.",
        messages=[{"role": "user", "content": "Critique this business proposal in Russian: identify unsupported assumptions, hidden costs, legal risks, and cheapest falsification test.\n" + proposal}],
        max_tokens=900,
    )
    audit = "".join(x.text for x in review.content if x.type == "text")
    report = f"Много денег — {date}\n\nПредложение OpenAI:\n{proposal}\n\nАудит Claude:\n{audit}"
    token = os.environ["TELEGRAM_BOT_TOKEN"]
    chat_id = os.environ["TELEGRAM_CHAT_ID"]
    for i in range(0, len(report), 3500):
        response = requests.post(f"https://api.telegram.org/bot{token}/sendMessage", json={"chat_id": chat_id, "text": report[i:i+3500]}, timeout=30)
        response.raise_for_status()
    print("Report sent")


if __name__ == "__main__":
    main()
