from aiogram.types import (InlineKeyboardButton, InlineKeyboardMarkup, KeyboardButton,
                           KeyboardButtonRequestUsers, ReplyKeyboardMarkup)

from texts import TEXTS


def _inline(*rows):
    return InlineKeyboardMarkup(inline_keyboard=[
        [InlineKeyboardButton(text=text, callback_data=data) for text, data in row] for row in rows
    ])


def main_menu(lang):
    t = TEXTS[lang]
    return _inline([(t["send"], "write")], [(t["find"], "find"), (t["settings"], "settings")])


def cancel_kb(lang):
    return _inline([(TEXTS[lang]["cancel"], "menu")])


def settings_kb(lang, theme, accept):
    t = TEXTS[lang]
    return _inline(
        [(t["lang"], "set:lang")],
        [(f"{t['theme']} {theme}", "set:theme")],
        [(t["accept_on" if accept else "accept_off"], "set:accept")],
        [(t["back"], "menu")],
    )


def contacts_kb(lang):
    t = TEXTS[lang]
    pick = KeyboardButton(text=t["pick"], request_users=KeyboardButtonRequestUsers(request_id=1, user_is_bot=False))
    return ReplyKeyboardMarkup(keyboard=[[pick], [KeyboardButton(text=t["back"])]],
                               resize_keyboard=True, one_time_keyboard=True)


def block_kb(lang, letter_id):
    return _inline([(TEXTS[lang]["block"], f"block:{letter_id}")])
