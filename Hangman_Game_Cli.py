

        
import random 
import optparse
import json
import os

def display_word():
    words = ["python", "programming", "computer", "hangman", "game"]
    chosen_word = random.choice(words)
    display = ""
    for _ in chosen_word:
        display += " _"
    print(display + "\n")
    return chosen_word

def commands():
    parser = optparse.OptionParser()
    parser.add_option("-s", "--start", action="store_true", dest="start", help="start the new game")
    parser.add_option("-n", "--number", dest="number_of_char", help="index of character you want to guess")
    parser.add_option("-c", "--char", dest="char", help="the character you want to guess")
    (option, args) = parser.parse_args()
    return option

def hangman(health):
    stages = [
        '''
         +---+
         |   |
         O   |
        /|\  |
        / \  |
             |
        =========''',
        '''
         +---+
         |   |
         O   |
        /|\  |
        /    |
             |
        =========''',
        '''
         +---+
         |   |
         O   |
        /|\  |
             |
             |
        =========''',
        '''
         +---+
         |   |
         O   |
        /|   |
             |
             |
        =========''',
        '''
         +---+
         |   |
         O   |
         |   |
             |
             |
        =========''',
        '''
         +---+
         |   |
             |
             |
             |
             |
        ========='''
    ]
    # index = 5 - health
    # if index < 0:
    #     index = 0
    # elif index > 5:
    #     index = 5
    print(stages[health])

def save_game(dic):
    with open('hangman_game.json', 'w') as f:
        json.dump(dic, f)

def load_game():
    try:
        with open('hangman_game.json', 'r') as f:
            return json.load(f)
    except FileNotFoundError:
        return None

def delete_game():
    try:
        os.remove('hangman_game.json')
    except FileNotFoundError:
        pass

def run_game():
    option = commands()

    if option.start:
        delete_game()
        word_first = display_word()
        game_word = list(word_first)
        client_word = ["-"] * len(game_word)
        dic = {"word": game_word, "client": client_word, "health": 5}
        save_game(dic)
        print("Game started! Use -n <index> -c <char> to guess a letter.")
        return

    if option.number_of_char is not None and option.char is not None:
        dic = load_game()
        if dic is None:
            print("First start a game with -s !!")
            return
        
        try:
            number = int(option.number_of_char)
        except ValueError:
            print("Number must be an integer")
            return
        
        if number < 0 or number >= len(dic["word"]):
            print("Number out of range")
            return
        
        char = option.char.lower()
        word = dic["word"]
        client_word = dic["client"]

        if word[number].lower() == char:
            print("Good job..\n")
            client_word[number] = char
            dic["client"] = client_word

            print("Current guess: " + "".join(client_word))

            if client_word == word:
                print("........ You Win .......")
                delete_game()
                return
            
            save_game(dic)
        else:
            dic["health"] -= 1
            print("Oh, no..\n")
            hangman(dic["health"])
            save_game(dic)
            if dic["health"] == 0:
                print("Game over! The word was: " + "".join(word))
                delete_game()
        return

    print("Please provide both -n <index> and -c <char> to guess or -s to start a new game.")

if __name__ == '__main__':
    run_game()