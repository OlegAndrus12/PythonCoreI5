"""Tic-tac-toe for two players in the console (while-loop version, compare with tictactoe_for.py).
Board idea from https://www.codewars.com/kata/5b817c2a0ce070ace8002be0

Free cells show their number. Players X and O take turns typing a free cell number.
Draw the board after every move; stop on a win or when the board is full.
"""

# A free cell holds its own number, a taken one holds "X" or "O".
board = list("123456789")
LINES = [
    (0, 1, 2), (3, 4, 5), (6, 7, 8),  # rows
    (0, 3, 6), (1, 4, 7), (2, 5, 8),  # columns
    (0, 4, 8), (2, 4, 6),  # diagonals
]

player = "X"
moves = 0
winner = None

while True:
    print()
    print(f" {board[0]} | {board[1]} | {board[2]} ")
    print("-----------")
    print(f" {board[3]} | {board[4]} | {board[5]} ")
    print("-----------")
    print(f" {board[6]} | {board[7]} | {board[8]} ")

    if winner:
        print(f"\n{winner} wins!")
        break

    if moves == 9:
        print("\nDraw!")
        break

    choice = input(f"\nPlayer {player}, choose a cell: ").strip()
    # A free cell still holds its number, so "is it on the board" = "is it free".
    if not choice.isdigit() or choice not in board:
        print("Pick a free cell number from the board.")
        continue

    board[int(choice) - 1] = player
    moves += 1

    for a, b, c in LINES:
        if board[a] == board[b] == board[c]:  # numbers differ, so only X X X or O O O match
            winner = player

    player = "O" if player == "X" else "X"
