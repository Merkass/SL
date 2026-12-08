BRAND = "Saymon Lyrics Raw"


def welcome() -> str:
    return (
        f"<b>✦ {BRAND}</b>\n"
        "━━━━━━━━━━━━━━━━━━\n\n"
        "Добро пожаловать.\n"
        "Выберите тип заявки ниже."
    )


def appeal_intro() -> str:
    return (
        f"<b>✉️ Обращение</b>\n"
        "━━━━━━━━━━━━━━━━━━\n\n"
        "Укажите <b>тему</b> запроса."
    )


def appeal_body() -> str:
    return (
        f"<b>✉️ Обращение</b>\n"
        "━━━━━━━━━━━━━━━━━━\n\n"
        "Опишите ваш <b>запрос</b>."
    )


def appeal_file() -> str:
    return (
        f"<b>✉️ Обращение</b>\n"
        "━━━━━━━━━━━━━━━━━━\n\n"
        "При желании прикрепите <b>файл</b>.\n"
        "<i>Файл не сохраняется на сервере бота — только пересылается админу.</i>"
    )


def track_title() -> str:
    return (
        f"<b>🎵 Заявка на трек</b>\n"
        "━━━━━━━━━━━━━━━━━━\n\n"
        "Укажите <b>название трека</b>."
    )


def track_composer() -> str:
    return (
        f"<b>🎵 Заявка на трек</b>\n"
        "━━━━━━━━━━━━━━━━━━\n\n"
        "Укажите <b>композитора</b>."
    )


def track_audio() -> str:
    return (
        f"<b>🎵 Заявка на трек</b>\n"
        "━━━━━━━━━━━━━━━━━━\n\n"
        "Прикрепите файл <b>трека</b>\n"
        "(аудио или документ)."
    )


def track_cover() -> str:
    return (
        f"<b>🎵 Заявка на трек</b>\n"
        "━━━━━━━━━━━━━━━━━━\n\n"
        "Прикрепите <b>обложку</b> трека\n"
        "(фото или документ)."
    )


def track_links() -> str:
    return (
        f"<b>🎵 Заявка на трек</b>\n"
        "━━━━━━━━━━━━━━━━━━\n\n"
        "При желании оставьте <b>ссылки</b>\n"
        "на авторство или на сам трек."
    )


def escape(text: str) -> str:
    return (
        text.replace("&", "&amp;")
        .replace("<", "&lt;")
        .replace(">", "&gt;")
    )


def user_card(user) -> str:
    username = f"@{user.username}" if user.username else "—"
    full_name = escape(user.full_name or "—")
    return (
        f"<b>Отправитель</b>\n"
        f"• Имя: <b>{full_name}</b>\n"
        f"• Username: {escape(username)}\n"
        f"• ID: <code>{user.id}</code>\n"
        f"• Язык: <code>{user.language_code or '—'}</code>\n"
        f"• Premium: {'да' if getattr(user, 'is_premium', False) else 'нет'}"
    )


def appeal_preview(data: dict) -> str:
    return (
        f"<b>✉️ Подтверждение обращения</b>\n"
        "━━━━━━━━━━━━━━━━━━\n\n"
        f"<b>Тема:</b> {escape(data.get('topic', '—'))}\n\n"
        f"<b>Запрос:</b>\n{escape(data.get('body', '—'))}\n\n"
        f"<b>Файл:</b> {'прикреплён' if data.get('file_id') else 'нет'}"
    )


def track_preview(data: dict) -> str:
    links = data.get("links") or "—"
    return (
        f"<b>🎵 Подтверждение заявки</b>\n"
        "━━━━━━━━━━━━━━━━━━\n\n"
        f"<b>Трек:</b> {escape(data.get('title', '—'))}\n"
        f"<b>Композитор:</b> {escape(data.get('composer', '—'))}\n"
        f"<b>Аудио:</b> {'✓' if data.get('audio_id') else '—'}\n"
        f"<b>Обложка:</b> {'✓' if data.get('cover_id') else '—'}\n"
        f"<b>Ссылки:</b>\n{escape(links)}"
    )


def appeal_admin(req_id: str, user, data: dict) -> str:
    return (
        f"<b>✦ Новое обращение</b>  <code>#{req_id}</code>\n"
        "━━━━━━━━━━━━━━━━━━\n\n"
        f"{user_card(user)}\n\n"
        f"<b>Тема:</b> {escape(data.get('topic', '—'))}\n\n"
        f"<b>Запрос:</b>\n{escape(data.get('body', '—'))}\n\n"
        f"<b>Файл:</b> {'ниже' if data.get('file_id') else 'нет'}"
    )


def track_admin(req_id: str, user, data: dict) -> str:
    links = data.get("links") or "—"
    return (
        f"<b>✦ Новая заявка на трек</b>  <code>#{req_id}</code>\n"
        "━━━━━━━━━━━━━━━━━━\n\n"
        f"{user_card(user)}\n\n"
        f"<b>Трек:</b> {escape(data.get('title', '—'))}\n"
        f"<b>Композитор:</b> {escape(data.get('composer', '—'))}\n"
        f"<b>Ссылки:</b>\n{escape(links)}\n\n"
        "<i>Файлы трека и обложки — ниже.</i>"
    )


def sent_user(kind: str) -> str:
    label = "Обращение" if kind == "appeal" else "Заявка на трек"
    return (
        f"<b>✦ {label} отправлено</b>\n"
        "━━━━━━━━━━━━━━━━━━\n\n"
        "Заявка передана на рассмотрение.\n"
        "Мы сообщим о решении."
    )


def decision_user(accepted: bool, kind: str) -> str:
    label = "Обращение" if kind == "appeal" else "Заявка на трек"
    if accepted:
        return (
            f"<b>✅ {label} принято</b>\n"
            "━━━━━━━━━━━━━━━━━━\n\n"
            "Ваша заявка одобрена администратором."
        )
    return (
        f"<b>❌ {label} отклонено</b>\n"
        "━━━━━━━━━━━━━━━━━━\n\n"
        "К сожалению, заявка отклонена."
    )


def cancelled() -> str:
    return (
        f"<b>✦ {BRAND}</b>\n"
        "━━━━━━━━━━━━━━━━━━\n\n"
        "Заявка отменена.\n"
        "Вы можете начать заново."
    )
