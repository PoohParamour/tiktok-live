# tiktok_print.py
from TikTokLive import TikTokLiveClient
from TikTokLive.events import CommentEvent, DisconnectEvent
from datetime import datetime
import re, asyncio, time

from print_text_direct import print_text

TIKTOK_ID = "nicrystals"
client = TikTokLiveClient(unique_id=TIKTOK_ID)

@client.on(CommentEvent)
async def on_comment(event: CommentEvent):
    text = (event.comment or "").strip()
    if re.fullmatch(r"\d+", text):
        number = text
        timestamp = datetime.now().strftime("%Y-%m-%d %H:%M")
        print_text("HM DIYCrystals", event.user.nickname, number, timestamp)
        print(f"พิมพ์แล้ว: {number} | จาก {event.user.nickname}")
    else:
        print(f"ข้าม: {text}")

# จับตอน disconnect
@client.on(DisconnectEvent)
async def on_disconnect(event: DisconnectEvent):
    print("[WARN] หลุดจาก TikTok Live, จะลองเชื่อมใหม่ใน 5 วินาที...")
    await asyncio.sleep(5)
    try:
        client.run()   # พยายามเชื่อมใหม่
    except Exception as e:
        print("[ERROR] reconnect fail:", e)

if __name__ == "__main__":
    while True:
        try:
            print(f"[INFO] Connecting to TikTok ID: {TIKTOK_ID}")
            client.run()
        except Exception as e:
            print("[ERROR] client crash:", e)
            time.sleep(5)  # รอแล้วลองใหม่
