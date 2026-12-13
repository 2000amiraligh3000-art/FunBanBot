import os
import threading
import random
from http.server import BaseHTTPRequestHandler, HTTPServer
from maxrubika import Bot


BOT_TOKEN = "DCAGGH0AIAJTICJPYLIXZPFIYXXYHQNHWNIIVLCUSESTCMHDPQDOGFJGMSYNDYRT"

class HealthCheckHandler(BaseHTTPRequestHandler):
    def do_GET(self):
        self.send_response(200)
        self.end_headers()
        self.wfile.write(b"Bot is alive!")

def run_health_server():
    port = int(os.environ.get("PORT", 10000))
    server = HTTPServer(("0.0.0.0", port), HealthCheckHandler)
    print(f"✅ Health check server running on port {port}")
    server.serve_forever()

bot = Bot(BOT_TOKEN, timeout=60)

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

if __name__ == "__main__":
    threading.Thread(target=run_health_server, daemon=True).start()
    print("بات در حال اتصال...")
    bot.run()