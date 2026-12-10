import ast
import pytest

# Load only constants and function definitions from app.py (skips the while loop)
with open("connect4.py", "r") as f:
    tree = ast.parse(f.read(), filename="app.py")

tree.body = [
    node for node in tree.body
    if isinstance(node, (ast.Import, ast.ImportFrom, ast.FunctionDef, ast.Assign))
    and not (isinstance(node, ast.Assign) and getattr(node.targets[0], "id", "") in ("board", "game_over", "turn"))
]

app_module = {}
exec(compile(tree, filename="app.py", mode="exec"), app_module)

ROW_COUNT = app_module["ROW_COUNT"]
COLUMN_COUNT = app_module["COLUMN_COUNT"]
create_board = app_module["create_board"]
drop_piece = app_module["drop_piece"]
is_valid_location = app_module["is_valid_location"]
get_next_open_row = app_module["get_next_open_row"]
winning_move = app_module["winning_move"]

@pytest.fixture
def empty_board():
    return create_board()

def test_board_starts_empty(empty_board):
    assert empty_board.shape == (ROW_COUNT, COLUMN_COUNT)
    assert empty_board.sum() == 0

@pytest.mark.parametrize("col", [0, 3, 6])
def test_first_drop_lands_on_bottom_row(empty_board, col):
    assert get_next_open_row(empty_board, col) == 0

def test_stacking_and_full_column(empty_board):
    col = 4
    assert is_valid_location(empty_board, col) is True

    # Fill the entire column
    for r in range(ROW_COUNT):
        assert get_next_open_row(empty_board, col) == r
        drop_piece(empty_board, r, col, 1)

    # Column is now full
    assert is_valid_location(empty_board, col) is False
    assert get_next_open_row(empty_board, col) is None

@pytest.mark.parametrize("start_col", [0, 1, 2, 3])
def test_horizontal_win_across_board(empty_board, start_col):
    for offset in range(4):
        drop_piece(empty_board, 0, start_col + offset, 1)

    assert winning_move(empty_board, 1) is True
    assert not winning_move(empty_board, 2)


def test_is_invalid_location(empty_board):
    col = 16
    assert is_valid_location(empty_board, col) is False
