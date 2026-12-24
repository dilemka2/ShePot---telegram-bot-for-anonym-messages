import time

from aiogram import Bot, F, Router
from aiogram.exceptions import TelegramAPIError
from aiogram.fsm.context import FSMContext
from aiogram.types import CallbackQuery, Message

from config import COOLDOWN
from database.db import add_letter, find_user, is_blocked, save_user
from keyboards.inline import CANCEL, WRITE, block_kb
from states.letter import Letter

router = Router()
last_sent: dict[int, float] = {}


@router.callback_query(F.data == "write")
async def write(call: CallbackQuery, state: FSMContext):
    save_user(call.from_user)
    await state.set_state(Letter.username)
    await call.message.answer("Who is it for? Send their tag, e.g. @username", reply_markup=CANCEL)
    await call.answer()


@router.message(Letter.username, F.text)
async def get_username(message: Message, state: FSMContext):
    username = message.text.strip().split("/")[-1].lstrip("@").lower()
    recipient = find_user(username)
    if not recipient:
        await message.answer("This person isn't using the bot yet 😔 Try another tag.", reply_markup=CANCEL)
        return
    await state.update_data(recipient=recipient)
    await state.set_state(Letter.text)
    await message.answer("Found them! Now write your letter (text only).", reply_markup=CANCEL)


@router.message(Letter.text, F.text)
async def send_letter(message: Message, state: FSMContext, bot: Bot):
    sender = message.from_user.id
    wait = COOLDOWN - (time.monotonic() - last_sent.get(sender, -COOLDOWN))
    if wait > 0:
        await message.answer(f"Please wait {int(wait) + 1} more sec.")
        return
    if len(message.text) > 3500:
        await message.answer("Too long, 3500 characters max.")
        return

    recipient = (await state.get_data())["recipient"]
    await state.clear()
    last_sent[sender] = time.monotonic()

    if not is_blocked(recipient, sender):
        letter_id = add_letter(sender, recipient)
        try:
            await bot.send_message(
                recipient,
                f"💌 You've got an anonymous letter:\n\n{message.text}",
                reply_markup=block_kb(letter_id),
            )
        except TelegramAPIError:
            await message.answer("Couldn't deliver it: they may have stopped the bot.", reply_markup=WRITE)
            return
    await message.answer("Letter sent 🤫", reply_markup=WRITE)
