"""
Модуль для загрузки и парсинга лабиринтов из текстовых файлов.

Этот модуль отвечает за восстановление внутренней структуры лабиринта
(трехмерного массива NumPy) из его текстового ASCII-представления.
"""

import math
import numpy as np

NORTH, EAST, SOUTH, WEST = 0, 1, 2, 3


def download_maze(path: str) -> np.ndarray | None:
    """
    Восстановление внутренней структуры лабиринта из файла

    Args:
        path: откуда загружать лабиринт (путь к файлу)
    Returns:
        Если лабиринт пустой, возвращается None в ином случае возвращается трехмерное
        представление лабиринта в виде массива NumPy
    """
    maze_text = ""

    with open(path, "r") as f:
        maze_text = f.readlines()

    filled_lines = [line for line in maze_text if line.strip()]

    cols = 0
    rows = 0
    if filled_lines:
        rows = len(filled_lines) // 2

        first_line = filled_lines[0].strip()
        first_line = first_line.replace("---", "-")

        cols = len(first_line) // 2

    if rows == 0 or cols == 0:
        print("Лабиринт пустой (количество строк или столбцов при прочтении оказалось равным 0)")
        return None

    maze = np.full((rows, cols, 4), False)

    for i in range(len(filled_lines) - 1):
        row_index = math.floor(i / 2)
        if i % 2 == 0:
            curr_line = filled_lines[i]

            col_index = 0
            for idx in range(1, len(curr_line), 4):
                if curr_line[idx] == "-":
                    maze[row_index][col_index][NORTH] = True
                    if row_index > 0:
                        maze[row_index - 1][col_index][SOUTH] = True
                col_index += 1

        else:
            curr_line = filled_lines[i].strip()

            col_index = 0
            pos_arr = []
            for idx in range(0, len(curr_line), 4):
                if curr_line[idx] == "|":
                    pos_arr.append(col_index)
                col_index += 1

            for idx in pos_arr:
                if idx == 0:
                    maze[row_index][0][WEST] = True
                elif idx == cols:
                    maze[row_index][cols - 1][EAST] = True
                else:
                    maze[row_index][idx - 1][EAST] = True
                    maze[row_index][idx][WEST] = True

    for idx in range(cols):
        maze[rows - 1][idx][SOUTH] = True

    return maze
