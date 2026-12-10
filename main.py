"""
Консольное приложение для генерации, решения и сохранения лабиринтов.

Программа использует алгоритм Sidewinder для генерации новых лабиринтов
и алгоритм DFS (Поиск в глубину) для нахождения пути от входа до выхода.

Возможности:
    - Генерация новых лабиринтов заданного размера.
    - Загрузка лабиринтов из текстового файла (.txt).
    - Сохранение лабиринта в виде текстового файла (.txt) или изображения (.png, .jpg).
    - Поиск пути от начальной точки до конечной и сохранение решенного лабиринта в виде картинки.
"""

import sys

import argparse
import numpy as np

from app.image_maze import draw_maze, draw_decided_maze, draw_text_maze
from app.maze import generation, search_path
from app.download_maze import download_maze
from app.check_arguments import check_arguments


if __name__ == "__main__":

    parser = argparse.ArgumentParser(
        description='Консольное приложение для генерации, решения и сохранения лабиринтов.'
                    '- Прежде чем загружать лабиринт из своего файла. Попробуйте '
                    'сгенерировать лабиринт и вывести его в текстовый файл, чтобы увидеть формат.'
                    '- Приложение предоставляет решение лабиринта в виде картинки'
    )
    action_group = parser.add_mutually_exclusive_group(required=True)
    action_group.add_argument(
        "-g", "--generate",
        action="store_true",
        help="Сгенерировать новый лабиринт"
    )
    action_group.add_argument(
        "-l", "--load",
        help="Путь до файла формата .txt, в котором хранится лабиринт"
    )
    parser.add_argument(
        "-r", "--rows",
        type=int,
        default=10,
        help="Высота лабиринта (по умолчанию 10, измеряется в ячейках)"
    )
    parser.add_argument(
        "-c", "--cols",
        type=int,
        default=10,
        help="Ширина лабиринта (по умолчанию 10, измеряется в ячейках)"
    )
    parser.add_argument(
        "-sim", "--save-img-maze",
        type=str,
        metavar="YOUR_PATH",
        help="Путь до файла, в котором будет храниться лабиринт (например: C:/Users/maze.png)"
    )
    parser.add_argument(
        "-stm", "--save-text-maze",
        type=str,
        metavar="YOUR_PATH",
        help="Путь до файла, в котором будет храниться лабиринт (например: C:/Users/maze.txt)"
    )
    parser.add_argument(
        "-sdm", "--save-decided-maze",
        type=str,
        metavar="YOUR_PATH",
        help="Путь до файла, в котором будет храниться решённый лабиринт"
             " (например: C:/Users/maze.png)"
    )

    args = parser.parse_args()
    if not check_arguments(args):
        sys.exit(1)

    if args.rows < 1 or args.cols < 1:
        print("Обязательно задайте для лабиринта количество строк > 0 и количество столбцов > 0.")
        sys.exit(1)

    maze = np.full((args.rows, args.cols, 4), False)
    if args.generate:
        maze = generation(args.rows, args.cols)
    elif args.load:
        maze = download_maze(args.load)
        if maze is None:
            sys.exit(1)
        args.rows, args.cols, _ = maze.shape

    if args.save_img_maze:
        draw_maze(args.rows, args.cols, maze, args.save_img_maze)

    if args.save_text_maze:
        draw_text_maze(args.rows, args.cols, maze, args.save_text_maze)

    if args.save_decided_maze:
        visited = np.full((args.rows, args.cols), False)
        maze_path = [(0, 0)]
        maze_path = search_path(0, 0, maze, visited, args.rows, args.cols, maze_path)
        if maze_path is None:
            print("\nОшибка: В данном лабиринте нет пути от старта до финиша.")
        else:
            draw_decided_maze(args.rows, args.cols, maze, maze_path, args.save_decided_maze)
