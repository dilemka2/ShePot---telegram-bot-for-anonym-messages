from aiogram import Router
from aiogram.fsm.context import FSMContext
from aiogram.types import Message

from keyboards.inline import CANCEL, WRITE

router = Router()


@router.message()
async def fallback(message: Message, state: FSMContext):
    if await state.get_state():
        await message.answer("Plain text only, please.", reply_markup=CANCEL)
    else:
        await message.answer("Tap the button to write a letter.", reply_markup=WRITE)
