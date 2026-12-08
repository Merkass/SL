from aiogram import Bot, F, Router
from aiogram.fsm.context import FSMContext
from aiogram.types import CallbackQuery, FSInputFile, Message

from bot import keyboards as kb
from bot import texts
from bot.config import ADMIN_IDS, title_path
from bot.media import send_titled
from bot.states import TrackForm
from bot.storage import create_request

router = Router()


@router.callback_query(F.data == "menu:track")
async def start_track(callback: CallbackQuery, state: FSMContext) -> None:
    await state.clear()
    await state.set_state(TrackForm.title)
    await callback.answer()
    await send_titled(callback.message, "track.png", texts.track_title(), kb.cancel_kb())


@router.message(TrackForm.title, F.text)
async def track_title(message: Message, state: FSMContext) -> None:
    await state.update_data(title=message.text.strip())
    await state.set_state(TrackForm.composer)
    await send_titled(message, "track.png", texts.track_composer(), kb.cancel_kb())


@router.message(TrackForm.title)
async def track_title_invalid(message: Message) -> None:
    await send_titled(message, "track.png", "Отправьте название текстом.", kb.cancel_kb())


@router.message(TrackForm.composer, F.text)
async def track_composer(message: Message, state: FSMContext) -> None:
    await state.update_data(composer=message.text.strip())
    await state.set_state(TrackForm.audio)
    await send_titled(message, "track.png", texts.track_audio(), kb.cancel_kb())


@router.message(TrackForm.composer)
async def track_composer_invalid(message: Message) -> None:
    await send_titled(message, "track.png", "Отправьте имя композитора текстом.", kb.cancel_kb())


@router.message(TrackForm.audio, F.audio | F.document | F.voice)
async def track_audio(message: Message, state: FSMContext) -> None:
    if message.audio:
        audio_id, audio_kind = message.audio.file_id, "audio"
    elif message.voice:
        audio_id, audio_kind = message.voice.file_id, "voice"
    else:
        audio_id, audio_kind = message.document.file_id, "document"

    await state.update_data(audio_id=audio_id, audio_kind=audio_kind)
    await state.set_state(TrackForm.cover)
    await send_titled(message, "track.png", texts.track_cover(), kb.cancel_kb())


@router.message(TrackForm.audio)
async def track_audio_invalid(message: Message) -> None:
    await send_titled(message, "track.png", "Прикрепите файл трека (аудио или документ).", kb.cancel_kb())


@router.message(TrackForm.cover, F.photo | F.document)
async def track_cover(message: Message, state: FSMContext) -> None:
    if message.photo:
        cover_id, cover_kind = message.photo[-1].file_id, "photo"
    else:
        cover_id, cover_kind = message.document.file_id, "document"

    await state.update_data(cover_id=cover_id, cover_kind=cover_kind)
    await state.set_state(TrackForm.links)
    await send_titled(message, "track.png", texts.track_links(), kb.skip_links_kb())


@router.message(TrackForm.cover)
async def track_cover_invalid(message: Message) -> None:
    await send_titled(message, "track.png", "Прикрепите обложку (фото или документ).", kb.cancel_kb())


@router.message(TrackForm.links, F.text)
async def track_links(message: Message, state: FSMContext) -> None:
    await state.update_data(links=message.text.strip())
    await state.set_state(TrackForm.confirm)
    data = await state.get_data()
    await send_titled(message, "confirm.png", texts.track_preview(data), kb.confirm_kb("track"))


@router.callback_query(TrackForm.links, F.data == "track:skip_links")
async def track_skip_links(callback: CallbackQuery, state: FSMContext) -> None:
    await state.update_data(links=None)
    await state.set_state(TrackForm.confirm)
    data = await state.get_data()
    await callback.answer()
    await send_titled(
        callback.message, "confirm.png", texts.track_preview(data), kb.confirm_kb("track")
    )


@router.message(TrackForm.links)
async def track_links_invalid(message: Message) -> None:
    await send_titled(
        message,
        "track.png",
        "Отправьте ссылки текстом или нажмите «Без ссылок».",
        kb.skip_links_kb(),
    )


@router.callback_query(TrackForm.confirm, F.data == "track:send")
async def track_send(callback: CallbackQuery, state: FSMContext, bot: Bot) -> None:
    data = await state.get_data()
    user = callback.from_user
    req = create_request("track", user.id, data)
    await state.clear()
    await callback.answer("Отправлено")

    for admin_id in ADMIN_IDS:
        msg = await bot.send_photo(
            chat_id=admin_id,
            photo=FSInputFile(title_path("admin.png")),
            caption=texts.track_admin(req.req_id, user, data),
            parse_mode="HTML",
            reply_markup=kb.admin_decision_kb(req.req_id),
        )
        req.admin_chat_id = admin_id
        req.admin_message_ids.append(msg.message_id)

        await _send_file(
            bot, admin_id, data["audio_kind"], data["audio_id"], f"🎵 Трек к заявке <code>#{req.req_id}</code>"
        )
        await _send_file(
            bot, admin_id, data["cover_kind"], data["cover_id"], f"🖼 Обложка к заявке <code>#{req.req_id}</code>"
        )

    await send_titled(callback.message, "sent.png", texts.sent_user("track"), kb.back_home_kb())


async def _send_file(bot: Bot, chat_id: int, kind: str, file_id: str, caption: str) -> None:
    if kind == "document":
        await bot.send_document(chat_id, file_id, caption=caption, parse_mode="HTML")
    elif kind == "photo":
        await bot.send_photo(chat_id, file_id, caption=caption, parse_mode="HTML")
    elif kind == "audio":
        await bot.send_audio(chat_id, file_id, caption=caption, parse_mode="HTML")
    elif kind == "voice":
        await bot.send_voice(chat_id, file_id, caption=caption, parse_mode="HTML")
