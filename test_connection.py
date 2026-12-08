import asyncio
import websockets
import json

JETSTREAM_URL = "wss://jetstream2.us-east.bsky.network/subscribe?wantedCollections=app.bsky.feed.post"

async def test_stream():
    async with websockets.connect(JETSTREAM_URL) as ws:
        print("Connected to Bluesky Jetstream! Waiting for posts...\n")
        count = 0
        async for message in ws:
            data = json.loads(message)
            # Har post ka actual text nikaalna
            if data.get("kind") == "commit":
                commit = data.get("commit", {})
                record = commit.get("record", {})
                text = record.get("text")
                if text:
                    print(f"📝 {text[:100]}")
                    count += 1
            if count >= 10:  # sirf 10 posts test ke liye
                break

asyncio.run(test_stream())