
from telethon import TelegramClient, events
from datetime import datetime
import pytz

api_id = 32116355
api_hash = 'c3bbf25bb16cc17132538ee321d88bda'

timezone = pytz.timezone("Asia/Yekaterinburg")

sent_users = set()

client = TelegramClient('session', api_id, api_hash)

@client.on(events.NewMessage(incoming=True))
async def handler(event):

    if not event.is_private:
        return

    user_id = event.sender_id

    now = datetime.now(timezone)
    hour = now.hour

    if hour >= 21 or hour < 10:

        if user_id not in sent_users:

            await event.reply(
                "Здравствуйте!\n\n"
                "К сожалению, сейчас операторы недоступны.\n"
                "Мы работаем с 10:00 до 21:00.\n\n"
                "Ваше сообщение получено. Мы обязательно ответим вам в рабочее время.\n"
                "Спасибо за понимание!"
            )

            sent_users.add(user_id)

print("Бот запущен...")

client.start()
client.run_until_disconnected()
