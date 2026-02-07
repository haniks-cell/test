import asyncio
import logging
from aiogram import Bot, Dispatcher, F, Router, types
from aiogram.filters.command import Command, CommandObject, CommandStart
from aiogram.types import ReplyKeyboardRemove
from sqlalchemy.ext.asyncio import AsyncSession


from database.models import Group
from keybords.keyboards import repkeyb, inlkeyb, create_inline, startkb

router = Router()

access_usr = [5125774016]

@router.message(CommandStart())
async def home (message: types.Message, session: AsyncSession):
    if message.from_user.id not in access_usr:
        return
    session.add(Group(
        name='test'
    ))
    # await message.answer('Привет', reply_markup=await create_inline(["main", "frst", "scn"]))
    await message.answer(f'Привет, Выберите цель\nid={message.from_user.id}', reply_markup=startkb)

@router.message(F.text == 'main')
async def first (message: types.Message):
    await message.answer('main', reply_markup=ReplyKeyboardRemove())

@router.callback_query(F.data == 'ress')
async def ress (callback: types.CallbackQuery):
    await callback.answer('')
    await callback.message.edit_text('main', reply_markup=await create_inline(["main", "frst", "scn"]))