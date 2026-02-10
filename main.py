import random
import time

print(r"""
   _____                 .__                    ______            __________        .__  .__   
  /     \ _____     ____ |__| ____             /  __  \           \______   \_____  |  | |  |  
 /  \ /  \\__  \   / ___\|  |/ ___\    ______  >      <   ______   |    |  _/\__  \ |  | |  |  
/    Y    \/ __ \_/ /_/  >  \  \___   /_____/ /   --   \ /_____/   |    |   \ / __ \|  |_|  |__
\____|__  (____  /\___  /|__|\___  >          \______  /           |______  /(____  /____/____/
        \/     \//_____/         \/                  \/                   \/      \/           
type exit to exit
""")

answers = [
    "It is certain", "It is decidedly so.", "Without a doubt.", "Yes, definitely.", 
    "You may rely on it.", "As I see it, yes.", "Most likely.", "Outlook good.",
    "Yes.", "Signs point to yes.", "Reply hazy, try again.",
    "Ask again later.", "Better not tell you now.",
    "Cannot predict now.", "Concentrate and ask again.",
    "Don't count on it.", 
    "My reply is no.", "My sources say no.", "Outlook not so good.", 
    "Very doubtful.", "Next week"]


run = True
while run:
    Input = input("ask a question and the ball will predict: ")
    if input == "exit":
        run = False
    print(random.choice(answers))