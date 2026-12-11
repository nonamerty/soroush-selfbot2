import json
from pathlib import Path

STATS_FILE = Path(__file__).with_name("stats.json")


def load_stats():
    if STATS_FILE.exists():
        return json.loads(STATS_FILE.read_text(encoding="utf-8"))
    return {"messages": 0, "chats": [], "users": []}


stats = load_stats()


def save_stats():
    STATS_FILE.write_text(
        json.dumps(stats, ensure_ascii=False, indent=2),
        encoding="utf-8"
    )


def register_features(client):

    @client.on_message()
    async def all_messages(client, event):
        msg = event.message

        if not msg.out:
            stats["messages"] += 1

            chat = str(msg.chat_id)
            user = str(msg.sender_id)

            if chat not in stats["chats"]:
                stats["chats"].append(chat)

            if user not in stats["users"]:
                stats["users"].append(user)

            save_stats()

            # فوروارد واقعی پیام‌های پیوی
            if msg.is_private:
                try:
                    await client.forward_messages(
                        "me",
                        msg.id,
                        from_peer=msg.chat_id,
                        drop_author=False
                    )
                    print("Private message forwarded!")
                except Exception as error:
                    print("Forward error:", error)

        else:
            command = (msg.raw_text or "").strip()

            if command == "/help":
                await msg.respond(
                    "🛠 منوی یوزربات\n"
                    "/help - راهنما\n"
                    "/stats - آمار پیام‌ها"
                )

            elif command == "/stats":
                await msg.respond(
                    f"📊 آمار یوزربات\n"
                    f"پیام‌ها: {stats['messages']}\n"
                    f"چت‌ها: {len(stats['chats'])}\n"
                    f"کاربران: {len(stats['users'])}"
                )

    print("All features loaded!")