from aiogram import Bot, F, Router
from aiogram.fsm.context import FSMContext
from aiogram.types import CallbackQuery, FSInputFile, Message

from bot import keyboards as kb
from bot import texts
from bot.config import ADMIN_IDS, title_path
from bot.media import send_titled
from bot.states import AppealForm
from bot.storage import create_request

router = Router()


@router.callback_query(F.data == "menu:appeal")
async def start_appeal(callback: CallbackQuery, state: FSMContext) -> None:
    await state.clear()
    await state.set_state(AppealForm.topic)
    await callback.answer()
    await send_titled(callback.message, "appeal.png", texts.appeal_intro(), kb.cancel_kb())


@router.message(AppealForm.topic, F.text)
async def appeal_topic(message: Message, state: FSMContext) -> None:
    await state.update_data(topic=message.text.strip())
    await state.set_state(AppealForm.body)
    await send_titled(message, "appeal.png", texts.appeal_body(), kb.cancel_kb())


@router.message(AppealForm.topic)
async def appeal_topic_invalid(message: Message) -> None:
    await send_titled(message, "appeal.png", "Отправьте тему текстом.", kb.cancel_kb())


@router.message(AppealForm.body, F.text)
async def appeal_body(message: Message, state: FSMContext) -> None:
    await state.update_data(body=message.text.strip())
    await state.set_state(AppealForm.file)
    await send_titled(message, "appeal.png", texts.appeal_file(), kb.skip_file_kb())


@router.message(AppealForm.body)
async def appeal_body_invalid(message: Message) -> None:
    await send_titled(message, "appeal.png", "Отправьте текст запроса.", kb.cancel_kb())


@router.message(AppealForm.file, F.document | F.photo | F.audio | F.voice | F.video)
async def appeal_file(message: Message, state: FSMContext) -> None:
    if message.document:
        file_id, file_kind = message.document.file_id, "document"
    elif message.photo:
        file_id, file_kind = message.photo[-1].file_id, "photo"
    elif message.audio:
        file_id, file_kind = message.audio.file_id, "audio"
    elif message.voice:
        file_id, file_kind = message.voice.file_id, "voice"
    else:
        file_id, file_kind = message.video.file_id, "video"

    await state.update_data(file_id=file_id, file_kind=file_kind)
    await state.set_state(AppealForm.confirm)
    data = await state.get_data()
    await send_titled(message, "confirm.png", texts.appeal_preview(data), kb.confirm_kb("appeal"))


@router.callback_query(AppealForm.file, F.data == "appeal:skip_file")
async def appeal_skip_file(callback: CallbackQuery, state: FSMContext) -> None:
    await state.update_data(file_id=None, file_kind=None)
    await state.set_state(AppealForm.confirm)
    data = await state.get_data()
    await callback.answer()
    await send_titled(
        callback.message, "confirm.png", texts.appeal_preview(data), kb.confirm_kb("appeal")
    )


@router.message(AppealForm.file)
async def appeal_file_invalid(message: Message) -> None:
    await send_titled(
        message,
        "appeal.png",
        "Прикрепите файл или нажмите «Без файла».",
        kb.skip_file_kb(),
    )


@router.callback_query(AppealForm.confirm, F.data == "appeal:send")
async def appeal_send(callback: CallbackQuery, state: FSMContext, bot: Bot) -> None:
    data = await state.get_data()
    user = callback.from_user
    req = create_request("appeal", user.id, data)
    await state.clear()
    await callback.answer("Отправлено")

    for admin_id in ADMIN_IDS:
        msg = await bot.send_photo(
            chat_id=admin_id,
            photo=FSInputFile(title_path("admin.png")),
            caption=texts.appeal_admin(req.req_id, user, data),
            parse_mode="HTML",
            reply_markup=kb.admin_decision_kb(req.req_id),
        )
        req.admin_chat_id = admin_id
        req.admin_message_ids.append(msg.message_id)

        if data.get("file_id") and data.get("file_kind"):
            await _forward_file(bot, admin_id, data["file_kind"], data["file_id"], req.req_id)

    await send_titled(callback.message, "sent.png", texts.sent_user("appeal"), kb.back_home_kb())


async def _forward_file(bot: Bot, chat_id: int, kind: str, file_id: str, req_id: str) -> None:
    caption = f"📎 Файл к заявке <code>#{req_id}</code>"
    senders = {
        "document": bot.send_document,
        "photo": bot.send_photo,
        "audio": bot.send_audio,
        "voice": bot.send_voice,
        "video": bot.send_video,
    }
    sender = senders.get(kind)
    if sender:
        await sender(chat_id, file_id, caption=caption, parse_mode="HTML")
