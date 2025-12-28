from telebot import TeleBot

TOKEN = '8298796810:AAHE8xBO8g6bxX2tszfejCGzZXE6rUnD1bk'

bot = TeleBot(TOKEN)

@bot.message_handler(commands=['start'])
def start(message):
    bot.send_message(message.chat.id,'Приветствую')

@bot.message_handler(commands=['1'])
def start(message):
    bot.send_message(message.chat.id,'1')

@bot.message_handler(commands=['sum'])
def sum(message):
    vals = message.text.split(' ')
    itog = int(vals[1]) + int(vals[2])
    bot.send_message(message.chat.id, itog)



#@bot.message_handler()
#def start(message):
#    bot.send_message(message.chat.id, message.text)


if __name__=='__main__':
    bot.polling(none_stop=True)