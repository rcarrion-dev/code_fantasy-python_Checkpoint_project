import os
import time
import random

user = ''
lvl = 1
hp = 100
atk = 0
mult = 5

class Enemy:
    def __init__(self, name, hp, atk, mult):
        self.name = name
        self.hp = hp
        self.max_hp = hp
        self.atk = atk
        self.mult = mult

    def take_dmg(self, dmg):
        self.hp -= dmg
        if self.hp < 0:
            self.hp = 0

    def is_alive(self):
        return self.hp > 0

def clear_screen():
    os.system('cls' if os.name == 'nt' else 'clear')

def parse_command(command):
    parts = command.strip().split()

    if len(parts) == 0:
        return None
    
    action = parts[0]
    target = None
    mult_used = 0

    if action == '//quit':
        return {
            'action': 'quit',
            'target': None,
            'mult': 0
        }
    
    if action == '//hack':
        if len(parts) < 2:
            return None
        
        target = parts[1]

        if len(parts) == 2:
            return {
                'action': 'hack',
                'target': target,
                'mult': 0
            }
        
        if len(parts) == 4 and parts[2] == '-m' and parts[3].startswith('MULT:'):
            try:
                mult_used = int(parts[3].split(':')[1])
                return {
                    'action': 'hack',
                    'target': target,
                    'mult': mult_used
                }
            except:
                return None
            
    if action == '//patch':
        if len(parts) < 2:
            return None
        
        target = parts[1]

        if len(parts) == 2:
            return {
                'action': 'patch',
                'target': target,
                'mult': 0
            }
        
        if len(parts) == 4 and parts[2] == '-m' and parts[3].startswith('MULT:'):
            try:
                mult_used = int(parts[3].split(':')[1])
                return {
                    'action': 'patch',
                    'target': target,
                    'mult': mult_used
                }
            except:
                return None
            
    if action == '//shield':
        if len(parts) == 2:
            return {
                'action': 'shield',
                'target': parts[1],
                'mult': 0
            }
    
    return None
        

def menu():
    clear_screen()
    print('=== CODE FANTASY ===\n')
    print('1. Start Game')
    print('2. Instructions')
    print('3. Exit\n')

def main():
    while True:
        menu()
        choice = input('Choose your option (1-3): ')
        while choice not in ['1', '2', '3']:
            print('Wrong input...\n')
            choice = input('Choose your option (1-3): ')

        if choice == '1':
            game()
        elif choice == '2':
            instruct()
        else:
            print('Connection terminated...')
            break


def start():
    clear_screen()
    print('-----------------------')
    print('|                     |')
    print('|     Code Fantasy    |')
    print('|                     |')
    print('-----------------------\n')

    print('Welcome to Code Fantasy, player...')
    print('This is an interactive console mini-RPG game')
    print('where you play as a hacker trying to get back')
    print('the only photo of your cat, that was stolen by')
    print('a cult of animal-loving hackers. Unfortunately,')
    print('the photo was erased from your disk when the attack')
    print('happened. Fight your way down to the depths of the')
    print('cult\'s server and save the picture of snowball.\n')
    
    global user
    while len(user.strip()) < 3:
        user = input('Enter your name (min 3 characters): ')

    print(f'{user}, link start!')
    main()

def instruct():
    clear_screen()
    print('Instructions:\n')
    print('The game consists of 3 levels in which you fight with')
    print('the cult. The fights are turn-based, but you have 3')
    print('chances to make a move correctly (or you\'re skipped).')
    print('The indicator with the \'MULT\' legend is used for adding a')
    print('multiplicator to your //hack and //patch commands.\n')
    print('Controls:\n')
    print('In Code Fantasy, unlike other games, you have to type')
    print('commands to do an action... and you better type it well.\n')
    print('//hack [enemy name] -m MULT:[number 1-5] | This is the basic')
    print('attack command, and it deals random damage.')
    print('//patch [your name]_hp -m MULT:[number 1-5] | This command heals')
    print('you by a random amount of health points (hp).')
    print('//shield [your name] | This command shields you from')
    print('all damage received in the next enemy turn.\n')
    print('You can add as much MULT as you want to the commands that allow it, but')
    print('keep in mind that you only gain +1 MULT when defeating an enemy.')
    print('Note that the \'-m MULT:[number 1-5]\' part of the command is not')
    print('necessary if you\'re not adding any MULT.\n')
    input('Press enter to return to the main menu...')

def game():
    global lvl
    lvl = 1

    for i in range (3):
        clear_screen()
        print('Loading game.')
        time.sleep(0.5)
        clear_screen()
        print('Loading game..')
        time.sleep(0.5)
        clear_screen()
        print('Loading game...')
        time.sleep(0.5)
    clear_screen()
    print('You find yourself accesing the cult\'s server.')
    print('It seems to be going easy, but all of a sudden,')
    print('you\'re being attacked.\n')
    input('Press enter to continue...')
    
    while True:
        if lvl == 1:
            lvl1()
        elif lvl == 2:
            clear_screen()
            print('You managed to beat the cultist, but deep')
            print('down, you know he won\'t be the only one...')
            print('Not long after, you\'re attacked again.\n')
            input('Press enter to continue...')
            lvl2()
        elif lvl == 3:
            clear_screen()
            print('You hacked down both attackers, so you')
            print('manage to access further into the server,')
            print('But someone is waiting for you at the end...\n')
            input('Press enter to continue...')
            lvl3()
        else:
            clear_screen()
            print('You barely survived the hacking of the boss')
            print('cultist, but you\'re finally there!')
            print('The photo of your beloved Snowball is in reach!\n')
            input('Press enter to continue...')
            ending()
            break

def lvl1():
    for i in range(3):
        clear_screen()
        print('Loading level 1.')
        time.sleep(0.5)
        clear_screen()
        print('Loading level 1..')
        time.sleep(0.5)
        clear_screen()
        print('Loading level 1...')
        time.sleep(0.5)

    global user, hp, mult, lvl
    enemy1 = Enemy('Cultist', 100, 0, 0)
    command = ''
    turn = 0
    shield_on = False

    while command != '//quit' and hp > 0 and enemy1.is_alive():

        if turn == 0:
            chances = 3

            while chances > 0:
                clear_screen()
                print('[LEVEL 1]                                                     Use the \'//quit\' command to exit the game\n')
                print(f'{user}:                  {enemy1.name}:')
                print(f'HP: {hp}/100           HP: {enemy1.hp}/{enemy1.max_hp}')
                print(f'MULT: {mult}/5       MULT: {enemy1.mult}/5\n')

                if shield_on:
                    print('Shield status: ACTIVE\n')

                print(f'Player\'s turn - Chances remaining: {chances}')
                command = input('> ')
                parsed = parse_command(command)

                if parsed is None:
                    chances -= 1
                    print(f'\nInvalid command - Chances remaining: {chances}')
                    time.sleep(2)

                    if chances == 0:
                        print('\nToo many errors... Turn skipped!')
                        time.sleep(2)
                        turn = 1
                    continue

                if parsed['action'] == 'quit':
                    print('Connection terminated...')
                    time.sleep(1)
                    exit()

                elif parsed['action'] == 'hack':
                    if parsed['target'].lower() != enemy1.name.lower():
                        chances -= 1
                        print(f'\nWrong target - Chances remaining: {chances}')
                        time.sleep(2)

                        if chances == 0:
                            print('\nToo many errors... Turn skipped!')
                            time.sleep(2)
                            turn = 1
                        continue

                    if parsed['mult'] > mult:
                        chances -= 1
                        print(f'\nNot enough MULT - Chances remaining: {chances}')
                        time.sleep(2)

                        if chances == 0:
                            print('\nToo many errors... Turn skipped!')
                            time.sleep(2)
                            turn = 1
                        continue

                    dmg = random.randint(15, 30) + (parsed['mult'] * 10)
                    mult -= parsed['mult']
                    enemy1.take_dmg(dmg)

                    print(f'\nYou hacked {enemy1.name} for {dmg} damage!')
                    time.sleep(2)

                    if not enemy1.is_alive():
                        print(f'\n{enemy1.name} was defeated!')
                        if mult < 5:
                            mult += 1
                            print('You gained +1 MULT!')
                        time.sleep(2)
                        lvl += 1
                        return 

                    turn = 1
                    break

                elif parsed['action'] == 'patch':
                    if parsed['target'].lower() != f'{user.lower()}_hp':
                        chances -= 1
                        print(f'\nWrong target - Chances remaining: {chances}')
                        time.sleep(2)

                        if chances == 0:
                            print('\nToo many errors... Turn skipped!')
                            time.sleep(2)
                            turn = 1
                        continue

                    if parsed['mult'] > mult:
                        chances -= 1
                        print(f'\nNot enough MULT - Chances remaining: {chances}')
                        time.sleep(2)

                        if chances == 0:
                            print('\nToo many errors... Turn skipped!')
                            time.sleep(2)
                            turn = 1
                        continue

                    heal = random.randint(15, 25) + (parsed['mult'] * 8)
                    mult -= parsed['mult']
                    hp += heal

                    if hp > 100:
                        hp = 100

                    print(f'\nYou restored {heal} HP!')
                    time.sleep(2)
                    turn = 1
                    break

                elif parsed['action'] == 'shield':
                    if parsed['target'].lower() != user.lower():
                        chances -= 1
                        print(f'\nWrong target - Chances remaining: {chances}')
                        time.sleep(2)

                        if chances == 0:
                            print('\nToo many errors... Turn skipped!')
                            time.sleep(2)
                            turn = 1
                        continue

                    shield_on = True
                    print('\nShield activated!')
                    time.sleep(2)
                    turn = 1
                    break

        else:
            clear_screen()
            print('[LEVEL 1]                                                     Use the \'//quit\' command to exit the game\n')
            print(f'{user}:                  {enemy1.name}:')
            print(f'HP: {hp}/100           HP: {enemy1.hp}/{enemy1.max_hp}')
            print(f'MULT: {mult}/5       MULT: {enemy1.mult}/5\n')

            enemy1.atk = random.randint(10, 15)
            enemy_dmg = enemy1.atk + (enemy1.mult * 5)

            if shield_on:
                print(f'{enemy1.name} attacked, but your shield blocked all damage!')
                shield_on = False
            else:
                hp -= enemy_dmg
                if hp < 0:
                    hp = 0
                print(f'{enemy1.name} attacked you for {enemy_dmg} damage!')

            time.sleep(2)

            if hp <= 0:
                print('\nYou were defeated...')
                time.sleep(2)
                return

            turn = 0

def lvl2():
    for i in range(3):
        clear_screen()
        print('Loading level 2.')
        time.sleep(0.5)
        clear_screen()
        print('Loading level 2..')
        time.sleep(0.5)
        clear_screen()
        print('Loading level 2...')
        time.sleep(0.5)

    global user, hp, mult, lvl
    enemy1 = Enemy('HiredHacker', 80, 0, 0)
    enemy2 = Enemy('Apprentice', 80, 0, 0)
    command = ''
    turn = 0
    shield_on = False

    while command != '//quit' and hp > 0 and (enemy1.is_alive() or enemy2.is_alive()):

        if turn == 0:
            chances = 3

            while chances > 0:
                clear_screen()
                print('[LEVEL 2]                                                     Use the \'//quit\' command to exit the game\n')
                print(f'{user}:')
                print(f'HP: {hp}/100')
                print(f'MULT: {mult}/5\n')

                print(f'{enemy1.name}:')
                print(f'HP: {enemy1.hp}/{enemy1.max_hp}')
                print(f'MULT: {enemy1.mult}/5\n')

                print(f'{enemy2.name}:')
                print(f'HP: {enemy2.hp}/{enemy2.max_hp}')
                print(f'MULT: {enemy2.mult}/5\n')

                if shield_on:
                    print('Shield status: ACTIVE\n')

                print(f'Player\'s turn - Chances remaining: {chances}')
                command = input('> ')
                parsed = parse_command(command)

                if parsed is None:
                    chances -= 1
                    print(f'\nInvalid command - Chances remaining: {chances}')
                    time.sleep(2)

                    if chances == 0:
                        print('\nToo many errors... Turn skipped!')
                        time.sleep(2)
                        turn = 1
                    continue

                if parsed['action'] == 'quit':
                    print('Connection terminated...')
                    time.sleep(1)
                    exit()

                elif parsed['action'] == 'hack':
                    target_name = parsed['target'].lower()

                    if target_name == enemy1.name.lower() and enemy1.is_alive():
                        target_enemy = enemy1
                    elif target_name == enemy2.name.lower() and enemy2.is_alive():
                        target_enemy = enemy2
                    else:
                        chances -= 1
                        print(f'\nWrong target - Chances remaining: {chances}')
                        time.sleep(2)

                        if chances == 0:
                            print('\nToo many errors... Turn skipped!')
                            time.sleep(2)
                            turn = 1
                        continue

                    if parsed['mult'] > mult:
                        chances -= 1
                        print(f'\nNot enough MULT - Chances remaining: {chances}')
                        time.sleep(2)

                        if chances == 0:
                            print('\nToo many errors... Turn skipped!')
                            time.sleep(2)
                            turn = 1
                        continue

                    dmg = random.randint(15, 30) + (parsed['mult'] * 10)
                    mult -= parsed['mult']
                    target_enemy.take_dmg(dmg)

                    print(f'\nYou hacked {target_enemy.name} for {dmg} damage!')
                    time.sleep(2)

                    if not target_enemy.is_alive():
                        print(f'\n{target_enemy.name} was defeated!')
                        time.sleep(2)

                    if not enemy1.is_alive() and not enemy2.is_alive():
                        if mult < 5:
                            mult += 1
                            print('You gained +1 MULT!')
                            time.sleep(2)
                        lvl += 1
                        return

                    turn = 1
                    break

                elif parsed['action'] == 'patch':
                    if parsed['target'].lower() != f'{user.lower()}_hp':
                        chances -= 1
                        print(f'\nWrong target - Chances remaining: {chances}')
                        time.sleep(2)

                        if chances == 0:
                            print('\nToo many errors... Turn skipped!')
                            time.sleep(2)
                            turn = 1
                        continue

                    if parsed['mult'] > mult:
                        chances -= 1
                        print(f'\nNot enough MULT - Chances remaining: {chances}')
                        time.sleep(2)

                        if chances == 0:
                            print('\nToo many errors... Turn skipped!')
                            time.sleep(2)
                            turn = 1
                        continue

                    heal = random.randint(15, 25) + (parsed['mult'] * 8)
                    mult -= parsed['mult']
                    hp += heal

                    if hp > 100:
                        hp = 100

                    print(f'\nYou restored {heal} HP!')
                    time.sleep(2)
                    turn = 1
                    break

                elif parsed['action'] == 'shield':
                    if parsed['target'].lower() != user.lower():
                        chances -= 1
                        print(f'\nWrong target - Chances remaining: {chances}')
                        time.sleep(2)

                        if chances == 0:
                            print('\nToo many errors... Turn skipped!')
                            time.sleep(2)
                            turn = 1
                        continue

                    shield_on = True
                    print('\nShield activated!')
                    time.sleep(2)
                    turn = 1
                    break

        else:
            clear_screen()
            print('[LEVEL 2]                                                     Use the \'//quit\' command to exit the game\n')
            print(f'{user}:')
            print(f'HP: {hp}/100')
            print(f'MULT: {mult}/5\n')

            print(f'{enemy1.name}:')
            print(f'HP: {enemy1.hp}/{enemy1.max_hp}')
            print(f'MULT: {enemy1.mult}/5\n')

            print(f'{enemy2.name}:')
            print(f'HP: {enemy2.hp}/{enemy2.max_hp}')
            print(f'MULT: {enemy2.mult}/5\n')

            total_dmg = 0
            attack_text = ''

            if enemy1.is_alive():
                enemy1.atk = random.randint(5, 10)
                total_dmg += enemy1.atk + (enemy1.mult * 5)
                attack_text += f'{enemy1.name} attacked! '

            if enemy2.is_alive():
                enemy2.atk = random.randint(5, 10)
                total_dmg += enemy2.atk + (enemy2.mult * 5)
                attack_text += f'{enemy2.name} attacked!'

            if shield_on:
                print(f'{attack_text}\nYour shield blocked all damage!')
                shield_on = False
            else:
                hp -= total_dmg
                if hp < 0:
                    hp = 0
                print(f'{attack_text}\nYou received {total_dmg} total damage!')

            time.sleep(2)

            if hp <= 0:
                print('\nYou were defeated...')
                time.sleep(2)
                return

            turn = 0

def lvl3():
    for i in range(3):
        clear_screen()
        print('Loading level 3.')
        time.sleep(0.5)
        clear_screen()
        print('Loading level 3..')
        time.sleep(0.5)
        clear_screen()
        print('Loading level 3...')
        time.sleep(0.5)

    global user, hp, mult, lvl
    enemy1 = Enemy('CultistBoss', 100, 0, 0)
    command = ''
    turn = 0
    shield_on = False

    while command != '//quit' and hp > 0 and enemy1.is_alive():

        if turn == 0:
            chances = 3

            while chances > 0:
                clear_screen()
                print('[LEVEL 1]                                                     Use the \'//quit\' command to exit the game\n')
                print(f'{user}:                  {enemy1.name}:')
                print(f'HP: {hp}/100           HP: {enemy1.hp}/{enemy1.max_hp}')
                print(f'MULT: {mult}/5       MULT: {enemy1.mult}/5\n')

                if shield_on:
                    print('Shield status: ACTIVE\n')

                print(f'Player\'s turn - Chances remaining: {chances}')
                command = input('> ')
                parsed = parse_command(command)

                if parsed is None:
                    chances -= 1
                    print(f'\nInvalid command - Chances remaining: {chances}')
                    time.sleep(2)

                    if chances == 0:
                        print('\nToo many errors... Turn skipped!')
                        time.sleep(2)
                        turn = 1
                    continue

                if parsed['action'] == 'quit':
                    print('Connection terminated...')
                    time.sleep(1)
                    exit()

                elif parsed['action'] == 'hack':
                    if parsed['target'].lower() != enemy1.name.lower():
                        chances -= 1
                        print(f'\nWrong target - Chances remaining: {chances}')
                        time.sleep(2)

                        if chances == 0:
                            print('\nToo many errors... Turn skipped!')
                            time.sleep(2)
                            turn = 1
                        continue

                    if parsed['mult'] > mult:
                        chances -= 1
                        print(f'\nNot enough MULT - Chances remaining: {chances}')
                        time.sleep(2)

                        if chances == 0:
                            print('\nToo many errors... Turn skipped!')
                            time.sleep(2)
                            turn = 1
                        continue

                    dmg = random.randint(15, 30) + (parsed['mult'] * 10)
                    mult -= parsed['mult']
                    enemy1.take_dmg(dmg)

                    print(f'\nYou hacked {enemy1.name} for {dmg} damage!')
                    time.sleep(2)

                    if not enemy1.is_alive():
                        print(f'\n{enemy1.name} was defeated!')
                        if mult < 5:
                            mult += 1
                            print('You gained +1 MULT!')
                        time.sleep(2)
                        lvl += 1
                        return 

                    turn = 1
                    break

                elif parsed['action'] == 'patch':
                    if parsed['target'].lower() != f'{user.lower()}_hp':
                        chances -= 1
                        print(f'\nWrong target - Chances remaining: {chances}')
                        time.sleep(2)

                        if chances == 0:
                            print('\nToo many errors... Turn skipped!')
                            time.sleep(2)
                            turn = 1
                        continue

                    if parsed['mult'] > mult:
                        chances -= 1
                        print(f'\nNot enough MULT - Chances remaining: {chances}')
                        time.sleep(2)

                        if chances == 0:
                            print('\nToo many errors... Turn skipped!')
                            time.sleep(2)
                            turn = 1
                        continue

                    heal = random.randint(15, 25) + (parsed['mult'] * 8)
                    mult -= parsed['mult']
                    hp += heal

                    if hp > 100:
                        hp = 100

                    print(f'\nYou restored {heal} HP!')
                    time.sleep(2)
                    turn = 1
                    break

                elif parsed['action'] == 'shield':
                    if parsed['target'].lower() != user.lower():
                        chances -= 1
                        print(f'\nWrong target - Chances remaining: {chances}')
                        time.sleep(2)

                        if chances == 0:
                            print('\nToo many errors... Turn skipped!')
                            time.sleep(2)
                            turn = 1
                        continue

                    shield_on = True
                    print('\nShield activated!')
                    time.sleep(2)
                    turn = 1
                    break

        else:
            clear_screen()
            print('[LEVEL 1]                                                     Use the \'//quit\' command to exit the game\n')
            print(f'{user}:                  {enemy1.name}:')
            print(f'HP: {hp}/100           HP: {enemy1.hp}/{enemy1.max_hp}')
            print(f'MULT: {mult}/5       MULT: {enemy1.mult}/5\n')

            enemy1.atk = random.randint(10, 15)
            enemy_dmg = enemy1.atk + (enemy1.mult * 5)

            if shield_on:
                print(f'{enemy1.name} attacked, but your shield blocked all damage!')
                shield_on = False
            else:
                hp -= enemy_dmg
                if hp < 0:
                    hp = 0
                print(f'{enemy1.name} attacked you for {enemy_dmg} damage!')

            time.sleep(2)

            if hp <= 0:
                print('\nYou were defeated...')
                time.sleep(2)
                return

            turn = 0

def ending():
    clear_screen()
    print("\nAccessing recovered file...\n")
    time.sleep(1.5)
    print("Decrypting image...\n")
    time.sleep(1.5)
    print("Rebuilding corrupted data...\n")
    time.sleep(1.5)
    print("snowball.jpg restored successfully.\n")
    time.sleep(2)

    clear_screen()

    print(r"""
.==============================================.
|                                              |
|                           .'\                |
|                          //  ;               |
|                         /'   |               |
|        .----..._    _../ |   \               |
|         \'---._ `.-'      `  .'              |
|          `.    '              `.             |
|            :            _,.    '.            |
|            |     ,_    (() '    |            |
|            ;   .'(().  '      _/__..-        |
|            \ _ '       __  _.-'--._          |
|            ,'.'...____'::-'  \     `'        |
|           / |   /         .---.              |
|     .-.  '  '  / ,---.   (     )             |
|    / /       ,' (     )---`-`-`-.._          |
|   : '       /  '-`-`-`..........--'\         |
|   ' :      /  /                     '.       |
|   :  \    |  .'         o             \      |
|    \  '  .' /          o       .       '     |
|     \  `.|  :      ,    : _o--'.\      |     |
|      `. /  '       ))    (   )  \>     |     |
|        ;   |      ((      \ /    \___  |     |
|        ;   |      _))      `'.-'. ,-'` '     |
|        |    `.   ((`            |/    /      |
|        \     ).  .))            '    .       |
|     ----`-'-'  `''.::.________:::mx'' ---    |
|                                              |
|                                              |
|                                              |
'=============================================='
""")

    time.sleep(2)

    print('\n...there you are.')
    time.sleep(2)
    print('Snowball is safe.\n')
    time.sleep(2)
    print('THANKS FOR PLAYING CODE FANTASY!\n')
    input('\nPress enter to finish the game...')
    exit()


    
start()

