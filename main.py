import random
from telegram import Update
from telegram.ext import Application, CommandHandler, ContextTypes

# Список публичных ссылок на фото
IMAGES = [
    "https://patrioty.org.ua/images/2018/02/20221929_ak_large.jpg",
    "https://animalworld.com.ua/images/2010/September/Raznoe/orangutan/orangutan_3.jpg",
    "https://static-eu-cdn.eporner.com/gallery/cM/O3/VUcsWEPO3cM/4501721-mama-show-us-your-bush-10_880x660.jpg"
]

# Текст подписи к фото
CAPTION = "жир потик"


# Обработчик команды /denismompicture
async def denismompicture(update: Update, context: ContextTypes.DEFAULT_TYPE) -> None:
    chat_id = update.effective_chat.id
    # Выбираем случайное изображение из списка
    photo_url = random.choice(IMAGES)
    # Отправляем фотографию по URL с подписью
    await context.bot.send_photo(chat_id=chat_id, photo=photo_url, caption=CAPTION)


def main():
    # Вставьте сюда токен вашего бота, полученный от BotFather
    app = Application.builder().token("8592555029:AAEArFS2BRJidnpnfl2CltsPrCBVWcuZp58").build()

    # Регистрируем обработчик команды /denismompicture
    app.add_handler(CommandHandler("denismompicture", denismompicture))

    # Запускаем бота в режиме polling
    app.run_polling()


if __name__ == '__main__':
    main()
