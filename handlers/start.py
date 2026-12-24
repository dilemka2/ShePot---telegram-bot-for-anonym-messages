import html

from aiogram import F, Router
from aiogram.filters import Command, CommandStart
from aiogram.fsm.context import FSMContext
from aiogram.types import CallbackQuery, Message

from database.db import save_user
from keyboards.inline import WRITE

router = Router()


@router.message(CommandStart())
async def start(message: Message, state: FSMContext):
    await state.clear()
    save_user(message.from_user)
    note = "" if message.from_user.username else "\n\n⚠️ To receive letters, add a username in Settings and press /start."
    await message.answer(
        f"Hi, {html.escape(message.from_user.first_name)}! 👋\n"
        "This is <b>HushNote</b>: send a letter and stay unknown." + note,
        reply_markup=WRITE,
        parse_mode="HTML",
    )


@router.message(Command("cancel"))
async def cancel_cmd(message: Message, state: FSMContext):
    await state.clear()
    await message.answer("Cancelled.", reply_markup=WRITE)


@router.callback_query(F.data == "cancel")
async def cancel(call: CallbackQuery, state: FSMContext):
    await state.clear()
    await call.message.answer("Cancelled.", reply_markup=WRITE)
    await call.answer()
