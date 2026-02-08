from telethon import TelegramClient, events
import asyncio
import logging

# === YOUR CONFIG (PASTE YOUR VALUES) ===
api_id = 20034155
api_hash = 'ea07e5427be16dd3a09f90c6b4924a98'
phone = '+8801605106375'  # ← CHANGE THIS

SOURCE_CHANNEL = '@mahimearninghub'  # ← CHANGE THIS (source you want to monitor)
DEST_CHANNEL = '@lalalalalalalalalahu'  # ← CHANGE THIS (your channel)

# Setup logging
logging.basicConfig(
    level=logging.INFO,
    format='%(asctime)s - %(message)s',
    handlers=[
        logging.FileHandler('forwarder.log'),
        logging.StreamHandler()
    ]
)

client = TelegramClient('forwarder_session', api_id, api_hash)

@client.on(events.NewMessage(chats=SOURCE_CHANNEL))
async def forward_handler(event):
    try:
        await client.forward_messages(DEST_CHANNEL, event.message)
        logging.info(f"✅ Forwarded [{event.message.id}] -> {DEST_CHANNEL}")
    except Exception as e:
        logging.error(f"❌ Forward error: {e}")

async def main():
    await client.start(phone)
    me = await client.get_me()
    logging.info(f"🚀 Forwarder started as {me.first_name}")
    logging.info(f"📥 Monitoring: {SOURCE_CHANNEL}")
    logging.info(f"📤 Forwarding to: {DEST_CHANNEL}")
    await client.run_until_disconnected()

if __name__ == '__main__':
    asyncio.run(main())