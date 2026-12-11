import spluspy
import asyncio
from datetime import datetime
from zoneinfo import ZoneInfo
from features import register_features

# اکانت اصلی
client = spluspy.Client("main_session")

register_features(client)


async def clock():
    while True:
        try:
            me = await client.get_me()
            name = me.first_name or "User"
            base_name = name.split(" | ")[0]

            iran_time = datetime.now(
                ZoneInfo("Asia/Tehran")
            ).strftime("%H:%M")

            await client.update_profile(
                first_name=f"{base_name} | {iran_time}"
            )

        except Exception as error:
            print("Clock error:", error)

        await asyncio.sleep(60)


async def main():
    await client.start()
    print("Main account connected!")

    asyncio.create_task(clock())

    await client.run_until_disconnected()


client.loop.run_until_complete(main())