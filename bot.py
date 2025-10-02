import os
import re

import discord

intents = discord.Intents.default()
intents.message_content = True

client = discord.Client(intents=intents)


@client.event
async def on_ready():
    print(f"We have logged in as {client.user}")


@client.event
async def on_message(message):
    if message.author == client.user:
        return

    if message.channel.name in ["game", "szamalos", "szamolos-v2"]:
        if not re.match(r"^-?\d+$", message.content.strip()):
            await message.delete()


client.run(os.getenv("DISCORD_TOKEN"))
