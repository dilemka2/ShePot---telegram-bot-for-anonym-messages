from aiogram.fsm.state import State, StatesGroup


class Letter(StatesGroup):
    username = State()
    text = State()
