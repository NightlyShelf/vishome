from aiogram import Router

from . import (
    status,
)


def get_routers() -> list[Router]:
    return [
        status.router,
    ]