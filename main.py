import discord
from discord.ext import commands
import os

intents = discord.Intents.default()
intents.message_content = True

bot = commands.Bot(command_prefix="!", intents=intents)

@bot.event
async def on_ready():
    print(f"Bot khdam: {bot.user}")

@bot.command()
async def ping(ctx):
    await ctx.send("Pong! Bot khdam!")

@bot.command()
async def salam(ctx):
    await ctx.send(f"Salam {ctx.author.mention} ! Labas 3lik?")

bot.run(os.getenv("MTU4MjU0NTM0MjA2MTIyNDEzMQ.GWb8ch.m4BSpxw1E7HX9pEY1ZhHmXSCpcHy-Abo-G8yGA"))
