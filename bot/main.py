
import os
import discord
from discord import app_commands
from dotenv import load_dotenv
from bot.commands.playlists import register_commands

# Load environment variables
load_dotenv()

TOKEN = os.getenv("DISCORD_TOKEN")


class MusicBot(discord.Client):

    def __init__(self):
        intents = discord.Intents.default()
        super().__init__(intents=intents)

        self.tree = app_commands.CommandTree(self)

    async def setup_hook(self):
        # Register slash commands with Discord
        await self.tree.sync()
        print("Slash commands synchronized!")


bot = MusicBot()


@bot.event
async def on_ready():
    print(f"Logged in as {bot.user}")
    print("Bot is online!")


@bot.tree.command(
    name="ping",
    description="Check whether the music bot is responding."
)
async def ping(interaction: discord.Interaction):
    latency = round(bot.latency * 1000)

    await interaction.response.send_message(
        f"Pong! Latency: {latency}ms"
    )
    
register_commands(bot.tree)


if not TOKEN:
    raise RuntimeError("DISCORD_TOKEN was not found in .env")

bot.run(TOKEN)
