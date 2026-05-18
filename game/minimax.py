import math

WIN_COMBINATIONS = [
    [0,1,2],
    [3,4,5],
    [6,7,8],
    [0,3,6],
    [1,4,7],
    [2,5,8],
    [0,4,8],
    [2,4,6]
]


def check_winner(board, player):

    for combo in WIN_COMBINATIONS:

        if (
            board[combo[0]] == player and
            board[combo[1]] == player and
            board[combo[2]] == player
        ):
            return True

    return False


def is_draw(board):
    return ' ' not in board


def available_moves(board):

    moves = []

    for i in range(9):

        if board[i] == ' ':
            moves.append(i)

    return moves


def minimax(board, depth, is_maximizing):

    if check_winner(board, 'O'):
        return 1

    if check_winner(board, 'X'):
        return -1

    if is_draw(board):
        return 0


    if is_maximizing:

        best_score = -math.inf

        for move in available_moves(board):

            board[move] = 'O'

            score = minimax(board, depth + 1, False)

            board[move] = ' '

            best_score = max(score, best_score)

        return best_score


    else:

        best_score = math.inf

        for move in available_moves(board):

            board[move] = 'X'

            score = minimax(board, depth + 1, True)

            board[move] = ' '

            best_score = min(score, best_score)

        return best_score


def best_move(board):

    best_score = -math.inf
    best_move_index = None

    for move in available_moves(board):

        board[move] = 'O'

        score = minimax(board, 0, False)

        board[move] = ' '

        if score > best_score:

            best_score = score
            best_move_index = move

    return best_move_index