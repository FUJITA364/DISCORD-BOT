import discord
from discord.ext import commands
import os
from dotenv import load_dotenv

load_dotenv()

intents = discord.Intents.default()
intents.message_content = True

bot = commands.Bot(command_prefix='!', intents=intents)

@bot.event
async def on_ready():
    print(f'{bot.user}でログインしました')

@bot.event
async def on_message(message):
    if message.author == bot.user:
        return
    
    greetings = ['こんにちは', 'こんばんは', 'おはよう', 'hello', 'hi', 'おつかれ', 'お疲れ様', 'はじめまして']
    
    if any(greeting in message.content.lower() for greeting in greetings):
        await message.channel.send('こんにちは！')
    
    await bot.process_commands(message)

if __name__ == '__main__':
    TOKEN = os.getenv('DISCORD_BOT_TOKEN')
    if not TOKEN:
        print('DISCORD_BOT_TOKENが設定されていません')
        exit(1)
    bot.run(TOKEN)