import discord
from discord.ext import commands

import os

TOKEN = os.getenv("TOKEN")
GUILD_ID = int(os.getenv("GUILD_ID"))


intents = discord.Intents.default()
intents.members = True  # needed to track members
intents.message_content = True  # needed to read messages

bot = commands.Bot(command_prefix="!", intents=intents)

# When a new member joins
@bot.event
async def on_member_join(member):
    try:
        await member.send("👋 Welcome! Please reply with your **full name** so I can set it as your server nickname.")
    except:
        print(f"Couldn't DM {member.name}. Maybe their DMs are closed.")

# When the bot receives a DM
@bot.event
async def on_message(message):
    if message.author == bot.user:
        return  # ignore itself
    
    # Only handle DMs
    if isinstance(message.channel, discord.DMChannel):
        guild = bot.get_guild(GUILD_ID)
        member = guild.get_member(message.author.id)

        if member:
            try:
                await member.edit(nick=message.content)  # set nickname
                await message.channel.send(f"✅ Your name has been set to **{message.content}** in the server!")
            except discord.Forbidden:
                await message.channel.send("⚠️ I don’t have permission to change your nickname.")
            except Exception as e:
                await message.channel.send("⚠️ Something went wrong.")
                print(e)
    else:
        await bot.process_commands(message)

bot.run(TOKEN)
