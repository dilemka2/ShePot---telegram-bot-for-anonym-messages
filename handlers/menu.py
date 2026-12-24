from aiogram import F, Router
from aiogram.filters import Command, CommandStart
from aiogram.fsm.context import FSMContext
from aiogram.types import CallbackQuery, Message, ReplyKeyboardRemove

from cards.render import THEMES
from database.db import get_settings, save_user, set_setting
from keyboards.inline import contacts_kb, main_menu, settings_kb
from texts import TEXTS

router = Router()
BACK = {t["back"] for t in TEXTS.values()}


@router.message(CommandStart())
@router.message(Command("menu", "cancel"))
async def start(message: Message, state: FSMContext):
    await state.clear()
    save_user(message.from_user)
    lang = get_settings(message.from_user.id)[0]
    await message.answer(TEXTS[lang]["hello"], reply_markup=main_menu(lang), parse_mode="HTML")


@router.message(F.text.in_(BACK))
async def back(message: Message, state: FSMContext):
    await state.clear()
    lang = get_settings(message.from_user.id)[0]
    await message.answer("👌", reply_markup=ReplyKeyboardRemove())
    await message.answer(TEXTS[lang]["menu"], reply_markup=main_menu(lang))


@router.callback_query(F.data == "menu")
async def menu(call: CallbackQuery, state: FSMContext):
    await state.clear()
    lang = get_settings(call.from_user.id)[0]
    await call.message.edit_text(TEXTS[lang]["menu"], reply_markup=main_menu(lang))
    await call.answer()


@router.callback_query(F.data == "find")
async def find(call: CallbackQuery, state: FSMContext):
    save_user(call.from_user)
    await state.clear()
    lang = get_settings(call.from_user.id)[0]
    await call.message.answer(TEXTS[lang]["pick_hint"], reply_markup=contacts_kb(lang))
    await call.answer()


@router.callback_query(F.data.startswith("set"))
async def settings(call: CallbackQuery):
    save_user(call.from_user)
    user_id = call.from_user.id
    lang, theme, accept = get_settings(user_id)
    action = call.data.partition(":")[2]
    if action:
        options, current = {"lang": (list(TEXTS), lang), "theme": (list(THEMES), theme), "accept": ([0, 1], accept)}[action]
        set_setting(user_id, action, options[(options.index(current) + 1) % len(options)])
        lang, theme, accept = get_settings(user_id)
    await call.message.edit_text(TEXTS[lang]["settings"], reply_markup=settings_kb(lang, theme, accept))
    await call.answer()
