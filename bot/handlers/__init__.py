from aiogram import Router

from bot.handlers import admin, appeal, common, track


def setup_routers() -> Router:
    root = Router()
    root.include_router(common.router)
    root.include_router(appeal.router)
    root.include_router(track.router)
    root.include_router(admin.router)
    return root
