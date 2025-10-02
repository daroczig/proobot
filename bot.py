import logging
import logging.handlers
import os
import re

import discord

# set up logging
logging.getLogger("discord.http").setLevel(logging.INFO)
logger = logging.getLogger("discord")
logger.handlers.clear()
logger.setLevel(logging.INFO)
formatter = logging.Formatter("%(asctime)s - %(name)s - %(levelname)s - %(message)s")
handlers = [
    logging.StreamHandler(),
    logging.handlers.RotatingFileHandler(
        filename="discord.log",
        encoding="utf-8",
        maxBytes=32 * 1024 * 1024,
        backupCount=5,
    ),
]
for handler in handlers:
    handler.setFormatter(formatter)
    logger.addHandler(handler)

# set up discord client
intents = discord.Intents.default()
intents.message_content = True
client = discord.Client(intents=intents)


# bot actions
@client.event
async def on_ready():
    logger.info(f"We have logged in as {client.user}")


@client.event
async def on_message(message):
    if message.author == client.user:
        return

    if message.channel.name in ["game", "szamalos", "szamolos-v2"]:
        if not re.match(r"^-?\d+$", message.content.strip()):
            logger.info(
                f"Deleting non-integer message '{message.content}' from @{message.author} in #{message.channel.name}"
            )
            await message.delete()


client.run(os.getenv("DISCORD_TOKEN"))
