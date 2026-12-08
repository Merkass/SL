from aiogram import Bot, F, Router
from aiogram.types import CallbackQuery, FSInputFile, InlineKeyboardMarkup

from bot import keyboards as kb
from bot import texts
from bot.config import ADMIN_IDS, title_path
from bot.storage import get_request, pop_request

router = Router()


@router.callback_query(F.data.startswith("adm:"))
async def admin_decision(callback: CallbackQuery, bot: Bot) -> None:
    if callback.from_user.id not in ADMIN_IDS:
        await callback.answer("Нет доступа", show_alert=True)
        return

    parts = callback.data.split(":")
    if len(parts) != 3:
        await callback.answer()
        return

    _, action, req_id = parts
    req = get_request(req_id)
    if not req:
        await callback.answer("Заявка уже обработана", show_alert=True)
        return

    accepted = action == "ok"
    pop_request(req_id)

    status = "✅ ПРИНЯТО" if accepted else "❌ ОТКЛОНЕНО"
    old = callback.message.caption or ""
    new_caption = f"{old}\n\n━━━━━━━━━━━━━━━━━━\n<b>{status}</b>"
    await callback.message.edit_caption(
        caption=new_caption,
        parse_mode="HTML",
        reply_markup=InlineKeyboardMarkup(inline_keyboard=[]),
    )
    await callback.answer("Готово")

    banner = "accepted.png" if accepted else "rejected.png"
    await bot.send_photo(
        chat_id=req.user_id,
        photo=FSInputFile(title_path(banner)),
        caption=texts.decision_user(accepted, req.kind),
        parse_mode="HTML",
        reply_markup=kb.back_home_kb(),
    )
