from aiogram import F, Router
from aiogram.types import CallbackQuery

from database.db import block_sender

router = Router()


@router.callback_query(F.data.startswith("block:"))
async def block(call: CallbackQuery):
    if block_sender(call.from_user.id, int(call.data.split(":")[1])):
        await call.answer("Sender blocked", show_alert=True)
    else:
        await call.answer()
