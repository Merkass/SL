from aiogram.fsm.state import State, StatesGroup


class AppealForm(StatesGroup):
    topic = State()
    body = State()
    file = State()
    confirm = State()


class TrackForm(StatesGroup):
    title = State()
    composer = State()
    audio = State()
    cover = State()
    links = State()
    confirm = State()
