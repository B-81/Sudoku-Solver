SIZE = 9


def find_empty(board):
    for row in range(SIZE):
        for col in range(SIZE):
            if board[row][col] == 0:
                return row, col
    return None


# Greedy optimization:
# choose cell with minimum possible values

def get_best_cell(board):
    best = None
    min_options = 10

    for row in range(SIZE):
        for col in range(SIZE):
            if board[row][col] == 0:
                options = 0

                for num in range(1, 10):
                    if is_valid(board, num, (row, col)):
                        options += 1

                if options < min_options:
                    min_options = options
                    best = (row, col)

    return best


def is_valid(board, num, pos):
    row, col = pos

    # Row check
    for i in range(SIZE):
        if board[row][i] == num and i != col:
            return False

    # Column check
    for i in range(SIZE):
        if board[i][col] == num and i != row:
            return False

    # Box check
    box_x = col // 3
    box_y = row // 3

    for i in range(box_y * 3, box_y * 3 + 3):
        for j in range(box_x * 3, box_x * 3 + 3):
            if board[i][j] == num and (i, j) != pos:
                return False

    return True


def solve(board):
    empty = get_best_cell(board)

    if not empty:
        return True

    row, col = empty

    for num in range(1, 10):
        if is_valid(board, num, (row, col)):
            board[row][col] = num

            if solve(board):
                return True

            board[row][col] = 0

    return False