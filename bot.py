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
        # enforce valid integer
        if not re.match(r"^-?\d+$", message.content.strip()):
            logger.info(
                f"Deleting non-integer message '{message.content}' from @{message.author} in #{message.channel.name}"
            )
            await message.delete()
            return

        # enforce increasing/decreasing sequence
        current_number = int(message.content.strip())
        try:
            async for last_message in message.channel.history(limit=2):
                if last_message.id != message.id:
                    if re.match(r"^-?\d+$", last_message.content.strip()):
                        last_number = int(last_message.content.strip())
                        good_numbers = [last_number + 1]
                        if message.channel.name in ["game", "szamolos-v2"]:
                            good_numbers.append(last_number - 1)
                        if current_number not in good_numbers:
                            logger.info(
                                f"Deleting wrong number message '{current_number}' (should be {good_numbers}) from @{message.author} in #{message.channel.name}"
                            )
                            await message.delete()
                    break
        except Exception as e:
            logger.error(f"Error fetching message history: {e}")


client.run(os.getenv("DISCORD_TOKEN"))
