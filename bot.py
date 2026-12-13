from maxrubika import Bot
import random

# ⚠️ توکن جدید خودت رو اینجا بذار
BOT_TOKEN = "DCAGGH0AIAJTICJPYLIXZPFIYXXYHQNHWNIIVLCUSESTCMHDPQDOGFJGMSYNDYRT"

bot = Bot(BOT_TOKEN)

@bot.on_command("start")
async def start(bot, event):
    await event.reply("سلام! من روی سرور هستم و ۲۴ ساعته بیدارم. 🌹\nدستورات:\n/dice - تاس\n/coin - شیر یا خط\n/fal - فال حافظ")

@bot.on_command("dice")
async def dice(bot, event):
    await event.reply(f"🎲 تاس: {random.randint(1, 6)}")

@bot.on_command("coin")
async def coin(bot, event):
    await event.reply(f"🪙 {random.choice(['شیر 🦁', 'خط ✏️'])}")

@bot.on_command("fal")
async def fal(bot, event):
    fales = ["ای دل غافل! امروز روز شانس توست. 🍀", "صبر پیشه کن، خبرهای خوب در راه است. ⏳", "لبخند بزن، گره‌های کارت باز می‌شود. 😊"]
    await event.reply(f"📜 فال: {random.choice(fales)}")

print("بات در حال اتصال...")
bot.run()