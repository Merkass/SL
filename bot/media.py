from aiogram.types import FSInputFile, Message, InlineKeyboardMarkup

from bot.config import title_path


async def send_titled(
    message: Message,
    banner: str,
    text: str,
    reply_markup: InlineKeyboardMarkup | None = None,
) -> Message:
    return await message.answer_photo(
        photo=FSInputFile(title_path(banner)),
        caption=text,
        parse_mode="HTML",
        reply_markup=reply_markup,
    )
