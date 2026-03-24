#!/usr/bin/python
import telebot
from telebot import types
import random
import threading
import requests
import json
import os
import logging
from datetime import datetime


TOKEN = os.getenv('TELEGRAM_BOT_TOKEN', '8701075423:AAEUa_u17lr2ljMk99FUGNgqagHqTwjqNyA')

 
bot = telebot.TeleBot(TOKEN)


user_last_index = {}

def get_main_menu():
    markup = types.ReplyKeyboardMarkup(resize_keyboard=True, row_width=2)
    markup.add('Help')
    return markup


@bot.message_handler(commands=['start'])
def start(message):
    bot.send_message(message.chat.id, "Привет! Я помогу тебе стать экологичнее. Нажми 'Help', чтобы получить случайный совет по экологии!", reply_markup=get_main_menu())

@bot.message_handler(func=lambda m: m.text == 'Help')
def send_eco_idea(message):
    data = {
        "ideas": [
            {"text": "Сортировать и перерабатывать отходы.", "image": "https://avatars.mds.yandex.net/i?id=06967a58c96705784db028a1e829fd93_l-12371805-images-thumbs&n=13"},
            {"text": "Отказаться от одноразовых товаров.", "image": "https://i0.wp.com/lekac.com/wp-content/uploads/2020/03/Single-Use-Plastic-2.jpg?resize=1024%2C677&ssl=1"},
            {"text": "Сдавать стеклянные бутылки.", "image": "https://s00.yaplakal.com/pics/pics_original/0/7/6/17431670.png"},
            {"text": "Акции по типу - сдай бутылку, получи деньги.", "image": "https://dumki.by/media/images/news/194/content/taromat600.jpg"},
            {"text": "Сокращать использование пластика.", "image": "https://cdod.pogranichny.org/wp-content/uploads/sites/5/2023/10/odnorazovaya-poschuda-960x640-1-768x512.jpg"},
            {"text": "Поддерживать экологически чистые продукты.", "image": "https://bonduelle.ru/storage/posts/00e05920ba36949c5e87115563e9cd4f.jpeg"},
            {"text": "Участвовать в акциях по очистке среды.", "image": "https://avatars.mds.yandex.net/i?id=3d38dcffe0dbe59d5312afd16e4261b6_l-5264150-images-thumbs&n=13"},
            {"text": "Сокращать потребление энергии и воды.", "image": "https://avatars.mds.yandex.net/i?id=44f895eeeb07e4f6a8f6e4e7ccacd629afdf70d6-4556204-images-thumbs&n=13"},
            {"text": "Использовать меньше упаковки.", "image": "https://c8.alamy.com/comp/2J4KPEC/vector-environmentally-friendly-biodegradable-paper-bag-against-not-degradable-plastic-2J4KPEC.jpg"},
            {"text": "Сделать компост из органических отходов.", "image": "https://avatars.mds.yandex.net/i?id=c27e6157aaee7e199a1f5c2d3e76b165_l-5869782-images-thumbs&n=13"},
            {"text": "Использовать многоразовые сумки и контейнеры.", "image": "https://ir.ozone.ru/s3/multimedia-1-s/7996181320.jpg"}
        ]
    }
    
    user_id = message.chat.id
    last_index = user_last_index.get(user_id)
    
   
    available_indices = [i for i in range(len(data['ideas'])) if i != last_index]
    current_index = random.choice(available_indices)
    user_last_index[user_id] = current_index

    item = data['ideas'][current_index]
    text = item['text']
    image_url = item['image'] if item['image'] != "URL_HERE" else f"https://picsum.photos/seed/{random.randint(1,1000)}/800/600"
    
    try:
        bot.send_photo(message.chat.id, image_url, caption=text, reply_markup=get_main_menu())
        logging.info(f"Отправлен совет: {text} пользователю: {message.from_user.username} (ID: {message.from_user.id})")
    except Exception as e:
        bot.send_message(message.chat.id, text, reply_markup=get_main_menu())
        logging.error(f"Ошибка при отправке фото: {e}")



if __name__ == '__main__':
    logging.basicConfig(level=logging.INFO)
    print("Бот запущен...")
    bot.infinity_polling()