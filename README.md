<div align="center">

# 💌 HushNote

**Anonymous postcards in Telegram. Say it quietly 🤫**

![Python](https://img.shields.io/badge/Python-3.10+-3776AB?logo=python&logoColor=white)
![aiogram](https://img.shields.io/badge/aiogram-3.x-2CA5E0?logo=telegram&logoColor=white)
![Pillow](https://img.shields.io/badge/Pillow-image_rendering-ff69b4)
![SQLite](https://img.shields.io/badge/SQLite-database-003B57?logo=sqlite&logoColor=white)

</div>

## ✨ Features

- ✉️ Send an anonymous letter by `@username`
- 👥 Pick a recipient with Telegram’s contact picker
- 🖼️ Every letter is drawn as a postcard, in 3 styles: `classic`, `love`, `night`
- 🌐 Interface in English, Russian and Ukrainian
- 🛡️ Sender blocking, a 30-second cooldown and an option to turn letters off

## 🚀 Quick start

1. Create a bot with [@BotFather](https://t.me/BotFather) and copy its token.
2. Install the dependencies:

```bash
python -m pip install -r requirements.txt
```

3. Set the token and run the bot.

**Windows (PowerShell)**

```powershell
$env:BOT_TOKEN="your_token"
python bot.py
```

**Linux / macOS**

```bash
BOT_TOKEN="your_token" python3 bot.py
```

## 📁 Project structure

```text
├── bot.py          # entry point
├── config.py       # token and settings
├── texts.py        # translations
├── assets/         # Caveat font and its license
├── cards/          # postcard rendering
├── database/       # SQLite queries
├── handlers/       # menu and letters
├── keyboards/      # buttons
└── states/         # dialog steps
```

## 🔒 Privacy

The recipient doesn’t see who sent a letter. The database does store sender and recipient IDs (not the text) so that blocking works, which means whoever runs the bot can see who wrote to whom.

## ⚠️ Limitations

- The recipient must have started the bot.
- Up to 600 characters per letter.
- Emoji don’t appear on postcards.

## 📜 Credits

The [Caveat](https://github.com/google/fonts/tree/main/ofl/caveat) font is licensed under the SIL Open Font License.
