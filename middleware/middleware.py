from typing import Any, Awaitable, Callable

from aiogram import BaseMiddleware
from aiogram.types import TelegramObject

class Some_Outer_Middleware(BaseMiddleware):
    async def __call__(
            self,
            handler : Callable[[TelegramObject, dict[str, Any]], Awaitable[Any]],
            event : TelegramObject,
            data: dict[str, Any]
        ) -> Any:



        result = await handler(event, data)

        return result