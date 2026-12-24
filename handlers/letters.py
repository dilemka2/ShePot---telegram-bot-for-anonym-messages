import asyncio
import time

from aiogram import Bot, F, Router
from aiogram.exceptions import TelegramAPIError
from aiogram.fsm.context import FSMContext
from aiogram.types import BufferedInputFile, CallbackQuery, Message, ReplyKeyboardRemove

from cards.render import clean, render
from config import COOLDOWN
from database.db import (add_letter, block_sender, find_user, get_settings, is_blocked,
                         save_user, user_exists)
from keyboards.inline import block_kb, cancel_kb, main_menu
from states.letter import Letter
from texts import TEXTS

router = Router()
last_sent: dict[int, float] = {}


def lang_of(user_id):
    return get_settings(user_id)[0]


async def ask_letter(message, state, lang, recipient):
    if not get_settings(recipient)[2]:
        await message.answer(TEXTS[lang]["closed"], reply_markup=main_menu(lang))
        return
    await state.update_data(recipient=recipient)
    await state.set_state(Letter.text)
    await message.answer(TEXTS[lang]["write_letter"], reply_markup=cancel_kb(lang))


@router.callback_query(F.data == "write")
async def write(call: CallbackQuery, state: FSMContext):
    save_user(call.from_user)
    lang = lang_of(call.from_user.id)
    await state.set_state(Letter.username)
    await call.message.answer(TEXTS[lang]["ask_tag"], reply_markup=cancel_kb(lang))
    await call.answer()


@router.message(F.users_shared)
async def picked(message: Message, state: FSMContext):
    lang = lang_of(message.from_user.id)
    recipient = message.users_shared.users[0].user_id
    await state.clear()
    await message.answer("👌", reply_markup=ReplyKeyboardRemove())
    if not user_exists(recipient):
        await message.answer(TEXTS[lang]["not_found"], reply_markup=main_menu(lang))
        return
    await ask_letter(message, state, lang, recipient)


@router.message(Letter.username, F.text)
async def get_username(message: Message, state: FSMContext):
    lang = lang_of(message.from_user.id)
    recipient = find_user(message.text.strip().split("/")[-1].lstrip("@").lower())
    if not recipient:
        await message.answer(TEXTS[lang]["not_found"], reply_markup=cancel_kb(lang))
        return
    await ask_letter(message, state, lang, recipient)


@router.message(Letter.text, F.text)
async def send_letter(message: Message, state: FSMContext, bot: Bot):
    sender = message.from_user.id
    lang = lang_of(sender)
    text = clean(message.text)
    error = None
    if time.monotonic() - last_sent.get(sender, -COOLDOWN) < COOLDOWN:
        error = "wait"
    elif len(text) > 600 or text.count("\n") > 15:
        error = "too_long"
    elif not text:
        error = "only_text"
    if error:
        await message.answer(TEXTS[lang][error], reply_markup=cancel_kb(lang))
        return

    recipient = (await state.get_data())["recipient"]
    await state.clear()
    last_sent[sender] = time.monotonic()
    to_lang, _, accept = get_settings(recipient)
    if not accept:
        await message.answer(TEXTS[lang]["closed"], reply_markup=main_menu(lang))
        return

    if not is_blocked(recipient, sender):
        theme = get_settings(sender)[1]  # the sender picks the card style
        picture = await asyncio.to_thread(render, text, theme, TEXTS[to_lang]["card_title"])
        try:
            await bot.send_photo(recipient, BufferedInputFile(picture, "letter.png"),
                                 reply_markup=block_kb(to_lang, add_letter(sender, recipient)))
        except TelegramAPIError:
            await message.answer(TEXTS[lang]["failed"], reply_markup=main_menu(lang))
            return
    await message.answer(TEXTS[lang]["sent"], reply_markup=main_menu(lang))


@router.callback_query(F.data.startswith("block:"))
async def block(call: CallbackQuery):
    done = block_sender(call.from_user.id, int(call.data.split(":")[1]))
    await call.answer(TEXTS[lang_of(call.from_user.id)]["blocked"] if done else None, show_alert=done)


@router.message()
async def fallback(message: Message, state: FSMContext):
    lang = lang_of(message.from_user.id)
    if await state.get_state():
        await message.answer(TEXTS[lang]["only_text"], reply_markup=cancel_kb(lang))
    else:
        await message.answer(TEXTS[lang]["menu"], reply_markup=main_menu(lang))
