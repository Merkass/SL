from aiogram.types import InlineKeyboardButton, InlineKeyboardMarkup
from aiogram.utils.keyboard import InlineKeyboardBuilder


def main_menu() -> InlineKeyboardMarkup:
    kb = InlineKeyboardBuilder()
    kb.row(
        InlineKeyboardButton(text="✉️  Обращение", callback_data="menu:appeal"),
        InlineKeyboardButton(text="🎵  Заявка на трек", callback_data="menu:track"),
    )
    return kb.as_markup()


def cancel_kb() -> InlineKeyboardMarkup:
    kb = InlineKeyboardBuilder()
    kb.row(InlineKeyboardButton(text="✖  Отмена", callback_data="menu:cancel"))
    return kb.as_markup()


def skip_file_kb() -> InlineKeyboardMarkup:
    kb = InlineKeyboardBuilder()
    kb.row(InlineKeyboardButton(text="⏭  Без файла", callback_data="appeal:skip_file"))
    kb.row(InlineKeyboardButton(text="✖  Отмена", callback_data="menu:cancel"))
    return kb.as_markup()


def skip_links_kb() -> InlineKeyboardMarkup:
    kb = InlineKeyboardBuilder()
    kb.row(InlineKeyboardButton(text="⏭  Без ссылок", callback_data="track:skip_links"))
    kb.row(InlineKeyboardButton(text="✖  Отмена", callback_data="menu:cancel"))
    return kb.as_markup()


def confirm_kb(prefix: str) -> InlineKeyboardMarkup:
    kb = InlineKeyboardBuilder()
    kb.row(
        InlineKeyboardButton(text="✅  Отправить", callback_data=f"{prefix}:send"),
        InlineKeyboardButton(text="✖  Отмена", callback_data="menu:cancel"),
    )
    return kb.as_markup()


def admin_decision_kb(req_id: str) -> InlineKeyboardMarkup:
    kb = InlineKeyboardBuilder()
    kb.row(
        InlineKeyboardButton(text="✅  Принять", callback_data=f"adm:ok:{req_id}"),
        InlineKeyboardButton(text="❌  Отклонить", callback_data=f"adm:no:{req_id}"),
    )
    return kb.as_markup()


def back_home_kb() -> InlineKeyboardMarkup:
    kb = InlineKeyboardBuilder()
    kb.row(InlineKeyboardButton(text="🏠  В меню", callback_data="menu:home"))
    return kb.as_markup()
