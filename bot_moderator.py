import asyncio
from aiogram import Bot, Dispatcher, types, F

TOKEN = "8530867382:AAEzrJ1qCWliOGOAIabMF2YJduwvfYlKSck"

BAD_WORDS = ["Блять", "сучка", "Хуй", "хуйня","блять","бездарь","немощь","Сучка","хуй","миша гей"]

bot = Bot(token=TOKEN)
dp = Dispatcher()

@dp.message(F.text)
async def filter_messages(message: types.Message):
    text = message.text.lower()
    
    for word in BAD_WORDS:
        if word in text:
            try:
                await message.delete()
                
                warning = await message.answer(
                    f"@{message.from_user.username}, правила чата запрещают такие выражения"
                )
                
                await asyncio.sleep(5)
                await warning.delete()
                
            except Exception as e:
                print(f"Ошибка: {e}")
            break

async def main():
    print("Бот активен")
    await dp.start_polling(bot)

if __name__ == "__main__":
    asyncio.run(main())