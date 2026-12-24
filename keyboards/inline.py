from aiogram.types import InlineKeyboardButton, InlineKeyboardMarkup


def kb(text: str, data: str) -> InlineKeyboardMarkup:
    return InlineKeyboardMarkup(inline_keyboard=[[InlineKeyboardButton(text=text, callback_data=data)]])


WRITE = kb("✉️ Send anonymously", "write")
CANCEL = kb("✖️ Cancel", "cancel")


def block_kb(letter_id: int) -> InlineKeyboardMarkup:
    return kb("🚫 Block sender", f"block:{letter_id}")
