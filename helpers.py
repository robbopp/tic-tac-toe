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

winning_lines = (
     (1, 2, 3), (4, 5, 6), (7, 8, 9),
     (1, 4, 7), (2, 5, 8), (3, 6, 9),
     (1, 5, 9), (3, 5, 7)
)

def check_for_win(spots):
    for a, b, c in winning_lines:
        if spots[a] == spots[b] == spots[c] != ' ':
            return True
    return False