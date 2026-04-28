import asyncio
import os
import random
from dotenv import load_dotenv
from aiogram import Bot, Dispatcher, types
from aiogram.filters import Command

load_dotenv()

TOKEN = os.getenv("BOT_TOKEN")
if not TOKEN:
    print("Ошибка: не найден токен. Проверьте файл .env")
    exit()

bot = Bot(token=TOKEN)
dp = Dispatcher()

@dp.message(Command("start"))
async def send_welcome(message: types.Message):
    user_name = message.from_user.first_name
    
    welcome_text = f"""
    📚 Привет, {user_name}! Я твой школьный помощник.
    
    Я очень простой бот. Вот всё, что я умею:
    
    /start — начать общение (показать это сообщение)
    /help — показать список команд
    /motivation — получить мотивационную цитату
    /fact — узнать интересный факт об учёбе
    /homework — напоминание про уроки
    /todo — простой список дел на сегодня
    
    Чтобы получить помощь, напиши /help.
    """
    
    await message.answer(welcome_text)


@dp.message(Command("help"))
async def send_help(message: types.Message):
    help_text = """
    🤖 **Мои команды (простой помощник школьника):**
    
    /start — приветствие
    /help — эта справка
    /motivation — случайная цитата для поднятия настроения
    /fact — интересный факт о школе или науке
    /homework — шутливое напоминание сделать уроки
    /todo — показать или обновить список дел на сегодня
    
    ⚠️ Этот бот создан в учебных целях. Он не сохраняет данные между сеансами.
    
    Просто отправь любую из этих команд, и я отвечу!
    """

    await message.answer(help_text, parse_mode="Markdown")

motivation_quotes = [
    "«Учиться, учиться и ещё раз учиться!» — В.И. Ленин",
    "«Знание — сила» — Фрэнсис Бэкон",
    "«Тяжело в учении — легко в бою» — А.В. Суворов",
    "«Лучше поздно, чем никогда» — латинская пословица",
    "«Не бойтесь делать ошибки, бойтесь их повторять»",
    "«Сегодня ты стараешься — завтра получаешь результат»",
    "«Гений — это один процент вдохновения и девяносто девять процентов пота» — Томас Эдисон",
    "«Успех — это способность идти от неудачи к неудаче, не теряя энтузиазма» — Уинстон Черчилль",
    "«Образование — это то, что остаётся после того, как забываешь всё, чему учили в школе» — Альберт Эйнштейн"
]

@dp.message(Command("motivation"))
async def send_motivation(message: types.Message):
    quote = random.choice(motivation_quotes)
    
    response = f"💪 **Твоя порция мотивации:**\n\n{quote}"
    await message.answer(response, parse_mode="Markdown")

interesting_facts = [
    "Знаете ли вы, что самый молодой студент университета поступил в возрасте 8 лет? Это был американец Майкл Керни, который окончил университет в 10 лет.",
    "Слово «школа» происходит от греческого «схоле», что означает «досуг» или «свободное время». В Древней Греции школами называли места, где люди проводили свободное время в беседах и обучении.",
    "Самая большая школа в мире находится в Индии. В ней учится более 30 000 учеников одновременно!",
    "В Японии ученики сами убирают свои классы. Считается, что это воспитывает ответственность и уважение к труду.",
    "Самая старая школа в мире находится в Англии. Она была основана в 597 году и работает до сих пор! Это Кентерберийская королевская школа.",
    "Исследования показывают, что рукописные заметки запоминаются лучше, чем напечатанные на компьютере. Мозг лучше обрабатывает информацию, когда мы пишем от руки.",
    "В Финляндии школьникам задают очень мало домашних заданий, но при этом финские школьники показывают одни из лучших результатов в мире по успеваемости.",
    "Школьная форма появилась в Англии в XVI веке. Изначально её носили только ученики бедных школ, а потом традиция распространилась повсеместно."
]

@dp.message(Command("fact"))
async def send_fact(message: types.Message):
    fact = random.choice(interesting_facts)
    response = f"📖 **Интересный факт:**\n\n{fact}"
    await message.answer(response, parse_mode="Markdown")

homework_messages = [
    "📚 Не забудь сделать домашнее задание! Лучше сделать его сейчас, чем потом краснеть у доски.",
    "🎒 А ты уже сделал уроки? Если нет — самое время начать!",
    "✏️ Помни: домашнее задание — это твой ключ к пятёркам. Не ленись!",
    "📖 Маленький шаг каждый день приводит к большим результатам. Сделай уроки сегодня!",
    "💡 Знаешь, что полезнее игры в телефоне? Правильно — домашнее задание! (Шутка, но доля правды есть)",
    "⏰ Не откладывай на вечер то, что можно сделать сейчас. Уроки ждут!"
]

@dp.message(Command("homework"))
async def remind_homework(message: types.Message):
    message_text = random.choice(homework_messages)
    await message.answer(message_text)

todo_list = [
    "Повторить параграф по истории",
    "Решить 5 задач по математике",
    "Прочитать 10 страниц литературы"
]

@dp.message(Command("todo"))
async def show_todo(message: types.Message):
    if not todo_list:
        await message.answer("📝 У тебя пока нет дел на сегодня. Отдыхай! 🎉")
        return
    
    response = "📋 **Твой список дел на сегодня:**\n\n"
    for i, task in enumerate(todo_list, 1):
        response += f"{i}. {task}\n"
    response += "\n✏️ Чтобы добавить дело, напиши: /add [текст дела]\n"
    response += "❌ Чтобы удалить дело, напиши: /remove [номер]"
    
    await message.answer(response, parse_mode="Markdown")

@dp.message(Command("add"))
async def add_todo(message: types.Message):
    text = message.text
    parts = text.split(maxsplit=1)
    
    if len(parts) < 2:
        await message.answer("❌ Напиши дело, которое нужно добавить. Например: /add купить тетрадь")
        return
    
    new_task = parts[1]
    todo_list.append(new_task)
    await message.answer(f"✅ Добавлено дело: «{new_task}»")

@dp.message(Command("remove"))
async def remove_todo(message: types.Message):
    parts = message.text.split()
    
    if len(parts) < 2:
        await message.answer("❌ Укажи номер дела для удаления. Например: /remove 2")
        return
    
    try:
        task_number = int(parts[1])
    except ValueError:
        await message.answer("❌ Номер должен быть целым числом.")
        return
    
    if task_number < 1 or task_number > len(todo_list):
        await message.answer(f"❌ Нет дела с номером {task_number}. Всего дел: {len(todo_list)}")
        return
    
    removed_task = todo_list.pop(task_number - 1)
    await message.answer(f"🗑️ Удалено дело: «{removed_task}»")


async def main():
    print("✅ Бот-помощник успешно запущен!")
    print("Бот готов к работе. Нажми Ctrl+C для остановки.")
    
    await dp.start_polling(bot)

if __name__ == "__main__":
    asyncio.run(main())