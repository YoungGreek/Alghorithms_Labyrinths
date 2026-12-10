from app.maze import search_path, generation
import numpy as np
import pytest

NORTH, EAST, SOUTH, WEST = 0, 1, 2, 3


# Проверка, что DFS находит корректный путь
def test_dfs_finds_correct_path_ver1():

    rows, cols = 1, 1
    maze = np.full((rows, cols, 4), True)
    visited = np.full((rows, cols), False)

    result = search_path(0, 0, maze, visited, rows, cols, [(0, 0)])

    assert result == [(0, 0)]


# Проверка, что DFS находит корректный путь
def test_dfs_finds_correct_path_ver2():

    rows, cols = 2, 2
    maze = np.full((rows, cols, 4), False)

    maze[0][0][EAST] = True
    maze[0][1][WEST] = True

    visited = np.full((rows, cols), False)

    start_path = [(0, 0)]

    result = search_path(0, 0, maze, visited, rows, cols, start_path)

    assert result is not None
    assert result == [(0, 0), (1, 0), (1, 1)]


# Проверка, что если у ячейки есть стена, значит у соседа так же есть стена
# Доп. проверка, что в пути нет перескоков
def test_dfs_path_does_not_cross_walls():

    for i in range(5, 13):
        for j in range(5, 13):

            rows = i
            cols = j
            maze = generation(rows, cols)
            visited = np.full((rows, cols), False)
            path = [(0, 0)]
            path = search_path(0, 0, maze, visited, rows, cols, path)

            assert path is not None

            for idx in range(len(path) - 1):
                curr_r, curr_c = path[idx]
                next_r, next_c = path[idx + 1]

                # Если идем вниз
                if next_r == curr_r + 1:
                    assert not maze[curr_r][curr_c][SOUTH]
                    assert not maze[next_r][next_c][NORTH]
                # Если идем вверх
                elif next_r == curr_r - 1:
                    assert not maze[curr_r][curr_c][NORTH]
                    assert not maze[next_r][next_c][SOUTH]
                # Если идем вправо
                elif next_c == curr_c + 1:
                    assert not maze[curr_r][curr_c][EAST]
                    assert not maze[next_r][next_c][WEST]
                # Если идем влево
                elif next_c == curr_c - 1:
                    assert not maze[curr_r][curr_c][WEST]
                    assert not maze[next_r][next_c][EAST]
                else:
                    pytest.fail("Путь сделал невозможный прыжок (не на соседнюю клетку).")


# Проверка случая, когда нет пути между начальной и конечной ячейками
def test_dfs_no_path():

    rows, cols = 3, 3
    maze = np.full((rows, cols, 4), False)

    # Финиш полностью окружается стенами
    maze[2][2][NORTH] = True
    maze[1][2][SOUTH] = True
    maze[2][2][WEST] = True
    maze[2][1][EAST] = True

    visited = np.full((rows, cols), False)
    result = search_path(0, 0, maze, visited, rows, cols, [(0, 0)])

    assert result is None
