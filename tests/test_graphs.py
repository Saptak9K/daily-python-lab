from graphs.number_of_islands import num_islands


def grid(*rows: str) -> list[list[str]]:
    return [list(r) for r in rows]


def test_one_island():
    assert num_islands(grid("11110", "11010", "11000", "00000")) == 1


def test_three_islands():
    assert num_islands(grid("11000", "11000", "00100", "00011")) == 3


def test_diagonal_not_connected():
    assert num_islands(grid("10", "01")) == 2


def test_empty_grid():
    assert num_islands([]) == 0


def test_all_water():
    assert num_islands(grid("000", "000")) == 0
