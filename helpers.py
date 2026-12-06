def print_board(spots):
    board = (f" {spots[1]} | {spots[2]} | {spots[3]}\n"
                f"---+---+---\n"
                f" {spots[4]} | {spots[5]} | {spots[6]}\n"
                f"---+---+---\n"
                f" {spots[7]} | {spots[8]} | {spots[9]}")
    print("\n" + board + "\n")

def check_turn(turn):
    if turn % 2 == 0: 
        return 'O'
    else: 
        return 'X'

def check_for_win(spots):
    if (spots[1] == spots[2] == spots[3] and spots[1] != ' ') \
        or (spots[4] == spots[5] == spots[6] and spots[4] != ' ') \
        or (spots[7] == spots[8] == spots[9] and spots[7] != ' '):
            return True

    elif (spots[1] == spots[4] == spots[7] and spots[1] != ' ') \
        or (spots[2] == spots[5] == spots[8] and spots[2] != ' ') \
        or (spots[3] == spots[6] == spots[9] and spots[3] != ' '):
            return True

    elif (spots[1] == spots[5] == spots[9] and spots[1] != ' ') \
        or (spots[3] == spots[5] == spots[7] and spots[3] != ' '):
            return True
    else: 
        return False