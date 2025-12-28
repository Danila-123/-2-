from telebot import TeleBot
import db
from time import sleep

game = False
night = False

TOKEN = '8469047299:AAF3-U3kijfsjDgRzj1mwJ6oEU3rBJVIvjU'

bot = TeleBot(TOKEN)



@bot.message_handler(commands='play')
def game_on(message):
    if not game:
        bot.send_message(message.chat_id, text='Добро пожаловать')

@bot.message_handler(func=lambda m: m.text.lower() == 'готов' and m.chat.type == 'private')
def send_text(message):
    bot.send_message(message.chat.id, f'{message.from_user.first_name} играет')
    bot.send_message(message.from_user.id, 'Вы добавлены в игру')
    db.insert_player(message.from_user_id,username=message.from_user_id.first_name)

@bot.message_handler(commands=['kill'])
def kill(message):
    username = ' '.join(message.text.split(' ')[1:])
    usernames  = db.get_all_alive()
    mafia_usernames = db.get_mafia_usernames()
    if night and message.from_user.first_name in mafia_usernames:
        if not username in usernames:
            bot.send_message('')
            return
        voted = db.vote('mafia_vote', username,message.from_user.id)
        if voted:
            bot.send_message('')
            return
        bot.send_message()
    bot.send_message()



@bot.message_handler(commands=["game"])
def game_start(message):
    global game
    players = db.players_amount()
    if players >= 5 and not game:
        db.set_roles(players)
        players_roles = db.get_players_roles()
        mafia_usernames = db.get_mafia_usernames()
        for player_id, role in players_roles:
            bot.send_message(player_id, text=role)
            if role == 'mafia':
                bot.send_message(player_id,
                                 text=f'Все члены мафии:\n{mafia_usernames}')
        game = True
        bot.send_message(message.chat.id, text='Игра началась!')
        return
    bot.send_message(message.chat.id, text='недостаточно людей!')  

@bot.message_handler(commands=["kick"])
def kick(message):
    username = ' '.join(message.text.split(' ')[1:])
    usernames = db.get_all_alive()
    if not night:
        if not username in usernames:
            bot.send_message(message.chat.id, 'Такого имени нет')
            return
        voted = db.vote("cityzen_vote", username, message.from_user_id)
        if voted:
            bot.send_message(message.chat.id, 'Ваш голос учитан')
            return
        bot.send_message(message.chat.id, 'У вас больше нет права голосовать')
        return
    bot.send_message(message.chat.id, 'Сейчас ночь вы не можете никого выгнать')

def get_killed(night):
    if not night:
        username_killed = db.cityzens_kill()
        return f"Горожане выгнали: {username_killed}"
    username_killed = db.mafia_kill()
    return f"Мафия убила: {username_killed}"

def game_loop(message):
    global night, game
    bot.send_message(message.chat.id, "Добро пожаловать в игру! Вам дается 2 минуты, чтобы познакомиться")
    sleep(120)
    while True:
        msg = get_killed(night)
        bot.send_message(message.chat.id, msg)
        if not night:
            bot.send_message(message.chat.id, "Город засыпает, просыпается мафия")
        else:
            bot.send_message(message.chat.id, "Город просыпается. Наступил день")
        winner = db.check_winner()
        if winner == 'Мафия' or winner == 'Горожане':
            game = False
            bot.send_message(message.chat.id, 'Победили', winner)
        db.(dead=False)
        night = not night
        alive = db. get_all_alive()
        alive = '\n'.join(alive)
        bot.send_message(message.chat.id, text=f'В игре:\n{alive}')
        sleep(120)



if __name__=='__main__':
    bot.polling(none_stop=True)