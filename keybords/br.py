from aiogram.types import ReplyKeyboardMarkup, KeyboardButton, InlineKeyboardButton, InlineKeyboardMarkup
from aiogram.utils.keyboard import ReplyKeyboardBuilder, InlineKeyboardBuilder

startbr = InlineKeyboardMarkup(inline_keyboard=[
    [InlineKeyboardButton(text='Получить шаблон', callback_data='br_getshb')],
    [InlineKeyboardButton(text='Добавить Конфигурацию', callback_data='br_cfg')],
    [InlineKeyboardButton(text='Добавить вопрос', callback_data='br_addask')]
], resize_keyboard=True)