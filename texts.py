KEYS = "hello send find settings cancel back ask_tag not_found write_letter pick pick_hint wait too_long only_text sent failed closed card_title block blocked menu lang theme accept_on accept_off".split()

_RAW = {
    "en": ["Hi! This is <b>HushNote</b>: anonymous postcards 💌", "✉️ Write a letter", "👥 Pick from contacts", "⚙️ Settings", "✖️ Cancel", "⬅️ Back",
           "Send their @username", "This person isn't using the bot yet 😔", "Write your letter (up to 600 characters, emoji won't appear on the card).",
           "👤 Choose a person", "Tap the button below to choose a person.", "Please wait a little.", "Too long, 600 characters max.", "Please send text.",
           "Letter sent 🤫", "Couldn't deliver it.", "This person has turned letters off.", "A letter for you", "🚫 Block sender", "Sender blocked",
           "Menu", "🌐 Language: English", "🎨 Card:", "📬 Receiving letters: on", "📪 Receiving letters: off"],
    "ru": ["Привет! Это <b>HushNote</b>: анонимные открытки 💌", "✉️ Написать письмо", "👥 Найти в контактах", "⚙️ Настройки", "✖️ Отмена", "⬅️ Назад",
           "Отправь @юзернейм получателя", "Этого человека пока нет в боте 😔", "Напиши письмо (до 600 символов, эмодзи на открытке не появятся).",
           "👤 Выбрать человека", "Нажми кнопку внизу, чтобы выбрать человека.", "Подожди немного.", "Слишком длинно, максимум 600 символов.", "Отправь текст.",
           "Письмо отправлено 🤫", "Не получилось доставить.", "Этот человек отключил письма.", "Письмо для тебя", "🚫 Заблокировать отправителя", "Отправитель заблокирован",
           "Меню", "🌐 Язык: русский", "🎨 Открытка:", "📬 Приём писем: включён", "📪 Приём писем: выключен"],
    "uk": ["Привіт! Це <b>HushNote</b>: анонімні листівки 💌", "✉️ Написати листа", "👥 Знайти в контактах", "⚙️ Налаштування", "✖️ Скасувати", "⬅️ Назад",
           "Надішли @юзернейм отримувача", "Цієї людини ще немає в боті 😔", "Напиши листа (до 600 символів, емодзі на листівці не з'являться).",
           "👤 Обрати людину", "Натисни кнопку внизу, щоб обрати людину.", "Зачекай трохи.", "Занадто довго, максимум 600 символів.", "Надішли текст.",
           "Листа надіслано 🤫", "Не вдалося доставити.", "Ця людина вимкнула листи.", "Лист для тебе", "🚫 Заблокувати відправника", "Відправника заблоковано",
           "Меню", "🌐 Мова: українська", "🎨 Листівка:", "📬 Отримання листів: увімкнено", "📪 Отримання листів: вимкнено"],
}
TEXTS = {lang: dict(zip(KEYS, values, strict=True)) for lang, values in _RAW.items()}
