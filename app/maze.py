"""
В данном модуле реализованы функции по генерации лабиринта и нахождению пути
от ячейки (0, 0) до ячейки (rows - 1, cols - 1).
"""

import random
import numpy as np

NORTH, EAST, SOUTH, WEST = 0, 1, 2, 3


# алгоритм Sidewinder
def generation(rows: int, cols: int) -> np.ndarray:
    """
    Генерирует лабиринт по алгоритму Sidewinder. Работает следующим образом:
    Берём ячейку строки, добавляем её в пробег и подбрасываем монетку, если выпал 1 (орёл),
    ломаем правую стену, если выпал 0 (решка), из пробега выбираем рандомную ячейку,
    ломаем у неё верхнюю стену и очищаем пробег. Продолжаем движение по строке,
    дошли до конца, переходим на следующую строку и так далее.

    Граничные случаи: если мы в первой строке, ломаем только правые стены
    (иначе будут дырки в лабиринте). Если мы в последней ячейке строки, достаём
    рандомную ячейку из пробега и ломаем верхнюю стену этой ячейки.

    Временная сложность: O(rows * cols)
    Пространственная сложность: O(rows * cols)

    Args:
        rows: высота лабиринта (количество строк)
        cols: ширина лабиринта (количество столбцов)

    Returns:
        Массив формы (rows, cols, 4), где последняя ось - флаги стен в порядке
        NORTH, EAST, SOUTH, WEST. True - стена есть, False - стены нет
    """

    # Структура для хранения сетки лабиринта. По x, y - ячейки,
    # у каждой ячейки - 4 стороны (стены)
    maze = np.full((rows, cols, 4), True)

    for i in range(rows):

        # Массив для хранения ячеек, которые мы посетили в строке (для первой
        # строки не собираем), так как впоследствии данный массив будет использоваться,
        # чтобы сломать рандомную северную стену
        arr_mileage = []

        for j in range(cols):

            # Если первая строка лабиринта, можем ломать только восточные стены
            if i == 0 and j < cols - 1:
                maze[i][j][EAST] = False
                maze[i][j + 1][WEST] = False
                continue
            if i == 0 and j == cols - 1:
                continue

            arr_mileage.append(j)

            curr_value_coin = random.randint(0, 1)

            # Монетка выпала так, что мы ломаем стену на восток
            if curr_value_coin == 1:

                if j < cols - 1:
                    # Убираем правую и левую стену соседей
                    maze[i][j][EAST] = False
                    maze[i][j + 1][WEST] = False

                else:
                    # Дошли до конца, подкидываем монетку и стираем рандомную
                    # верхнюю и нижнюю границу соседей из arr_mileage
                    random_j = random.choice(arr_mileage)
                    maze[i][random_j][NORTH] = False
                    maze[i - 1][random_j][SOUTH] = False
                    arr_mileage = []

            else:

                # Подкидываем монетку и стираем рандомную
                # верхнюю и нижнюю границу соседей из arr_mileage
                random_j = random.choice(arr_mileage)
                maze[i][random_j][NORTH] = False
                maze[i - 1][random_j][SOUTH] = False
                arr_mileage = []

    return maze


def search_path(i: int, j: int, maze, visited,
                rows: int, cols: int, path: list) -> list | None:
    """
    Функция находит путь из ячейки (0,0) в ячейку (rows - 1, cols - 1).
    Работает на основе алгоритма DFS: рекурсивно проходит по ячейкам,
    если функция еще не была в ячейке. Если дошли до нужной ячейки,
    возвращается путь до неё, иначе None.

    Временная сложность: O(rows * cols)
    Пространственная сложность: O(rows * cols)

    Args:
        i - текущая строка
        j - текущая колонка
        maze - сам лабиринт представленный массивом (rows, cols, 4)
        visited - двумерный массив посещенных ячеек
        rows - количество строк
        cols - количество столбцов
        maze_path - массив, содержит путь из кортежей ячеек
    Returns:
        Массив, содержащий путь от ячейки (0,0) до ячейки (rows - 1, cols - 1)
    """
    if i == rows - 1 and j == cols - 1:
        return path

    visited[i][j] = True

    for cell in NORTH, EAST, SOUTH, WEST:
        if not maze[i][j][cell]:
            neighbour_i = ((cell == NORTH) * (i - 1) + (cell == SOUTH) *
                           (i + 1) + (cell == WEST) * i + (cell == EAST) * i)
            neighbour_j = ((cell == NORTH) * j + (cell == SOUTH) *
                           j + (cell == WEST) * (j - 1) + (cell == EAST) * (j + 1))

            if (-1 < neighbour_i < rows and -1 < neighbour_j < cols
                    and visited[neighbour_i][neighbour_j] == False):
                path.append((neighbour_i, neighbour_j))

                if search_path(neighbour_i, neighbour_j, maze, visited,
                               rows, cols, path) is not None:
                    return path

                path.pop()

    return None
