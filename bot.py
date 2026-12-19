import os
import json
import urllib.request

WEBHOOK_URL = os.getenv("DISCORD_WEBHOOK_URL")

def send_alert(message):
    if not WEBHOOK_URL:
        print("Falta configurar el webhook de Discord")
        return

    data = json.dumps({"content": message}).encode("utf-8")

    request = urllib.request.Request(
        WEBHOOK_URL,
        data=data,
        headers={"Content-Type": "application/json"},
        method="POST"
    )

    with urllib.request.urlopen(request) as response:
        print("Discord:", response.status)

if __name__ == "__main__":
    send_alert("🤖 SecureHabbo Market Bot iniciado.")
