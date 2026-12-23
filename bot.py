import os

import discord
from discord import app_commands
from dotenv import load_dotenv

load_dotenv()

TOKEN = os.environ["DISCORD_TOKEN"]
GUILD = discord.Object(id=int(os.environ["GUILD_ID"]))
MAINTAINER_ROLE_ID = int(os.environ["MAINTAINER_ROLE_ID"])


class Bot(discord.Client):
    def __init__(self):
        super().__init__(intents=discord.Intents.default())
        self.tree = app_commands.CommandTree(self)

    async def setup_hook(self):
        # Syncing to one server makes new commands appear instantly while testing
        self.tree.copy_global_to(guild=GUILD)
        await self.tree.sync(guild=GUILD)


bot = Bot()


@bot.event
async def on_ready():
    print(f"Logged in as {bot.user}")


@bot.tree.command(name="ping", description="Check that the bot is alive")
async def ping(interaction: discord.Interaction):
    await interaction.response.send_message("Pong", ephemeral=True)


@bot.tree.command(name="leaderboard", description="Show today's leaderboard")
async def leaderboard(interaction: discord.Interaction):
    is_maintainer = any(role.id == MAINTAINER_ROLE_ID for role in interaction.user.roles)
    text = "Leaderboard will go here"
    # Maintainers post it for everyone, other members see a private copy
    await interaction.response.send_message(text, ephemeral=not is_maintainer)


bot.run(TOKEN)