import tictactoe


def test_winner_detection():
    b = ["X", "X", "X", " ", " ", " ", " ", " ", " "]
    assert tictactoe.is_winner(b, "X")


def test_available_moves():
    b = ["X", " ", "O", " ", "X", " ", " ", "O", " "]
    moves = tictactoe.available_moves(b)
    assert set(moves) == {1, 3, 5, 6, 8}


def test_minimax_block():
    # Human X about to win, computer O must block
    board = ["X", "X", " ", " ", "O", " ", " ", " ", " "]
    move = tictactoe.computer_move(board, "O", "X")
    assert move == 2
