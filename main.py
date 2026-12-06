import os
from helpers import print_board, check_turn, check_for_win

spots = {1 : ' ', 2 : ' ', 3 : ' ', 4 : ' ', 5 : ' ', 6 : ' ', 7 : ' ', 8 : ' ', 9 : ' '}

playing = True
win = False
turn = 0
prev_turn = -1

while playing:
    os.system('cls' if os.name == 'nt' else 'clear')
    print_board(spots)

    if prev_turn == turn:
        print("Invalid spot. Try again.")
    prev_turn = turn
    print("Player " + check_turn(turn + 1) + ", enter a position (1-9): ")
    
    choice = input()
    
    if choice.isdigit() and int(choice) in spots:
        if spots[int(choice)] not in {'X', 'O'}:
            turn += 1
            spots[int(choice)] = check_turn(turn)

    if check_for_win(spots): 
        playing, win = False, True
    if turn > 8: 
        playing = False

os.system('cls' if os.name == 'nt' else 'clear')
print_board(spots)

if win:
    if check_turn(turn) == 'X':
        print("Player X wins!")
    else:
        print("Player O wins!")
else:
    print("Tie.")

print("Thanks for playing!")