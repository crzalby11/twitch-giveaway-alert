import os
import requests
from twitchio.ext import commands

CHANNEL = "jemmafoxsong"

KEYWORDS = [
    "you can no longer enter the giveaway",
    "no longer enter the giveaway",
    "giveaway closed"
]

TELEGRAM_TOKEN = os.environ["TELEGRAM_TOKEN"]
CHAT_ID = os.environ["CHAT_ID"]

def send_message(text):
    requests.post(
        f"https://api.telegram.org/bot{TELEGRAM_TOKEN}/sendMessage",
        data={
            "chat_id": CHAT_ID,
            "text": text
        }
    )

class Bot(commands.Bot):
    def __init__(self):
        super().__init__(
            token=os.environ["TWITCH_TOKEN"],
            prefix="!",
            initial_channels=[CHANNEL]
        )

    async def event_message(self, message):
        if message.echo:
            return

        msg = message.content.lower()

        for word in KEYWORDS:
            if word in msg:
                send_message(
                    "🎁 Giveaway chiuso tra poco!\n"
                    f"Messaggio: {message.content}"
                )
                break

bot = Bot()
bot.run()
