import asyncio
import logging
from aiogram import Bot, Dispatcher, F, Router, types
from aiogram.filters.command import Command, CommandObject, CommandStart
from aiogram.types import ReplyKeyboardRemove

from keybords.br import startbr
router = Router()

@router.callback_query(F.data == 'br_start')
async def ress (callback: types.CallbackQuery):
    await callback.answer('')
    await callback.message.edit_text('Выберите действие', reply_markup=startbr)