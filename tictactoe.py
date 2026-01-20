#!/usr/bin/env python3
"""
Simple Tic-Tac-Toe command line game where you play against the computer.
You can choose to be X or O. X always goes first.
The computer uses a minimax algorithm to play optimally.
"""
from typing import List, Optional, Tuple


WIN_COMBINATIONS = [
    (0, 1, 2),
    (3, 4, 5),
    (6, 7, 8),
    (0, 3, 6),
    (1, 4, 7),
    (2, 5, 8),
    (0, 4, 8),
    (2, 4, 6),
]


def print_board(board: List[str]) -> None:
    def cell(i):
        return board[i] if board[i] != " " else str(i + 1)

    print()
    print(f" {cell(0)} | {cell(1)} | {cell(2)} ")
    print("---+---+---")
    print(f" {cell(3)} | {cell(4)} | {cell(5)} ")
    print("---+---+---")
    print(f" {cell(6)} | {cell(7)} | {cell(8)} ")
    print()


def is_winner(board: List[str], s: str) -> bool:
    return any(all(board[i] == s for i in combo) for combo in WIN_COMBINATIONS)


def available_moves(board: List[str]) -> List[int]:
    return [i for i, v in enumerate(board) if v == " "]


def minimax(board: List[str], current: str, computer: str, human: str) -> Tuple[int, Optional[int]]:
    # Returns (score, move_index)
    if is_winner(board, computer):
        return 1, None
    if is_winner(board, human):
        return -1, None
    moves = available_moves(board)
    if not moves:
        return 0, None

    if current == computer:
        best_score = -2
        best_move = None
        for m in moves:
            board[m] = computer
            score, _ = minimax(board, human, computer, human)
            board[m] = " "
            if score > best_score:
                best_score = score
                best_move = m
        return best_score, best_move
    else:
        best_score = 2
        best_move = None
        for m in moves:
            board[m] = human
            score, _ = minimax(board, computer, computer, human)
            board[m] = " "
            if score < best_score:
                best_score = score
                best_move = m
        return best_score, best_move


def computer_move(board: List[str], computer: str, human: str) -> int:
    _, move = minimax(board, computer, computer, human)
    # fallback to first available (shouldn't happen)
    if move is None:
        moves = available_moves(board)
        move = moves[0]
    return move


def human_move(board: List[str]) -> int:
    while True:
        try:
            raw = input("Enter your move (1-9): ").strip()
            if raw.lower() in ("q", "quit", "exit"):
                raise KeyboardInterrupt
            pos = int(raw)
            if pos < 1 or pos > 9:
                print("Please enter a number between 1 and 9.")
                continue
            idx = pos - 1
            if board[idx] != " ":
                print("That square is already taken. Choose another.")
                continue
            return idx
        except ValueError:
            print("Please enter a valid number (1-9).")


def play_once():
    board = [" "] * 9
    symbol = ""
    while symbol not in ("X", "O"):
        symbol = input("Do you want to be X or O? (X goes first): ").strip().upper()
    human = symbol
    computer = "O" if human == "X" else "X"

    current = "X"  # X always starts

    print(f"You are {human}. Computer is {computer}.")

    while True:
        print_board(board)
        if current == human:
            print("Your turn.")
            move = human_move(board)
            board[move] = human
        else:
            print("Computer is thinking...")
            move = computer_move(board, computer, human)
            board[move] = computer
            print(f"Computer played {move + 1}.")

        # check for win/draw
        if is_winner(board, current):
            print_board(board)
            if current == human:
                print("You win! Congratulations!")
            else:
                print("Computer wins. Better luck next time.")
            return

        if not available_moves(board):
            print_board(board)
            print("It's a draw.")
            return

        current = computer if current == human else human


def main():
    print("Tic-Tac-Toe: Play against the computer (optimal).")
    try:
        while True:
            play_once()
            again = input("Play again? (y/n): ").strip().lower()
            if not again or again[0] != 'y':
                break
    except KeyboardInterrupt:
        print("\nGoodbye!")


if __name__ == "__main__":
    main()
