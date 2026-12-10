"""
Модуль для визуализации и экспорта лабиринтов.

Предоставляет функции для сохранения логической структуры лабиринта
(трехмерного массива) в удобные для восприятия форматы:
    - Текстовый формат (ASCII-графика), который можно открыть в любом блокноте.
    - Изображение (.png, .jpg), генерируемое с помощью библиотеки Pillow.
"""

import numpy as np
from PIL import Image, ImageDraw

CELL_SIZE = 20
WALL_SIZE = 3

NORTH, EAST, SOUTH, WEST = 0, 1, 2, 3


def draw_text_maze(rows: int, cols: int, maze: np.ndarray, path: str) -> None:
    """
    Функция создает строку (изображение лабиринта) с помощью следующего набора символов:
    | - вертикальная стена
    + - граница ячейки
    --- - горизонтальная стена

    Далее полученная строка помещается в текстовый файл, формат .txt.

    Args:
        rows: количество строк
        cols: количество столбцов
        maze: трехмерное представление лабиринта в виде NumPy массива
        path: путь для сохранения текстового файла
    """
    full_line = ""

    line = "+"
    for j in range(cols):
        if maze[0][j][NORTH]:
            line += "---"
        else:
            line += "   "
        line += "+"
    full_line += line + "\n"

    for i in range(rows):
        line = ""
        for j in range(cols):
            if maze[i][j][WEST]:
                line += "|"
            else:
                line += " "
            line += "   "
        if maze[i][-1][EAST]:
            line += "|"
        full_line += line + "\n"

        line = "+"
        for j in range(cols):
            if maze[i][j][SOUTH]:
                line += "---"
            else:
                line += "   "
            line += "+"
        full_line += line + "\n"

    with open(path, 'w') as f:
        f.write(full_line)


def draw_maze(rows: int, cols: int, maze: np.ndarray, path: str) -> None:
    """
    Функция рисует лабиринт с помощью PILOW

    Далее полученный рисунок сохраняется в файл формата png или jpg.

    Args:
        rows: количество строк
        cols: количество столбцов
        maze: трехмерное представление лабиринта в виде NumPy массива
        path: путь для сохранения текстового файла
    """
    height = rows * (CELL_SIZE + WALL_SIZE) + WALL_SIZE
    width = cols * (CELL_SIZE + WALL_SIZE) + WALL_SIZE

    img = Image.new('RGB', (width, height), color='white')
    draw = ImageDraw.Draw(img)

    for j in range(cols):
        if maze[0][j][NORTH]:
            x = j * (CELL_SIZE + WALL_SIZE) + WALL_SIZE
            y = 0
            draw.line((x - 1, y, x + CELL_SIZE + 1, y), fill='black', width=WALL_SIZE)

    for i in range(rows):
        y = i * (CELL_SIZE + WALL_SIZE) + WALL_SIZE
        for j in range(cols):
            x = j * (CELL_SIZE + WALL_SIZE) + WALL_SIZE

            if maze[i][j][WEST]:
                draw.line((x, y - 4, x, y + CELL_SIZE + 1),
                          fill='black', width=WALL_SIZE)

        x = (cols - 1) * (CELL_SIZE + WALL_SIZE) + WALL_SIZE
        draw.line((x + CELL_SIZE, y - 1, x + CELL_SIZE, y + CELL_SIZE + 1),
                  fill='black', width=WALL_SIZE)

        for j in range(cols):
            x = j * (CELL_SIZE + WALL_SIZE) + WALL_SIZE
            if maze[i][j][SOUTH]:
                draw.line((x - 1, y + CELL_SIZE, x + CELL_SIZE + 1, y + CELL_SIZE),
                          fill='black', width=WALL_SIZE)

    img.save(path)


def draw_decided_maze(rows: int, cols: int, maze, maze_path: list, file_path: str) -> None:
    """
    Функция рисует решённый лабиринт с помощью PILOW
    Путь представляется в виде последовательности зелёных кружков

    Далее полученный рисунок сохраняется в файл формата png или jpg.

    Args:
        rows: количество строк
        cols: количество столбцов
        maze: трехмерное представление лабиринта в виде NumPy массива
        maze_path: путь от (0, 0) до (rows, cols)
        file_path: путь для сохранения текстового файла
    """
    height = rows * (CELL_SIZE + WALL_SIZE) + WALL_SIZE
    width = cols * (CELL_SIZE + WALL_SIZE) + WALL_SIZE

    img = Image.new('RGB', (width, height), color='white')
    draw = ImageDraw.Draw(img)

    for j in range(cols):
        if maze[0][j][NORTH]:
            x = j * (CELL_SIZE + WALL_SIZE) + WALL_SIZE
            y = 0
            draw.line((x - 1, y, x + CELL_SIZE + 1, y),
                      fill='black', width=WALL_SIZE)

    for i in range(rows):
        y = i * (CELL_SIZE + WALL_SIZE) + WALL_SIZE
        for j in range(cols):
            x = j * (CELL_SIZE + WALL_SIZE) + WALL_SIZE

            if maze[i][j][WEST]:
                draw.line((x, y - 4, x, y + CELL_SIZE + 1),
                          fill='black', width=WALL_SIZE)

        x = (cols - 1) * (CELL_SIZE + WALL_SIZE) + WALL_SIZE
        draw.line((x + CELL_SIZE, y - 1, x + CELL_SIZE, y + CELL_SIZE + 1),
                  fill='black', width=WALL_SIZE)

        for j in range(cols):
            x = j * (CELL_SIZE + WALL_SIZE) + WALL_SIZE
            if maze[i][j][SOUTH]:
                draw.line((x - 1, y + CELL_SIZE, x + CELL_SIZE + 1, y + CELL_SIZE),
                          fill='black', width=WALL_SIZE)

    for cell in maze_path:
        x = cell[1] * (CELL_SIZE + WALL_SIZE) + WALL_SIZE + CELL_SIZE // 2
        y = cell[0] * (CELL_SIZE + WALL_SIZE) + WALL_SIZE + CELL_SIZE // 2

        draw.circle((x, y, x + 5, y + 5), 5,
                    fill='green', width=CELL_SIZE)

    img.save(file_path)
