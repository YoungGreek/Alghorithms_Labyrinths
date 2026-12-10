from app.maze import generation, search_path
import numpy as np

NORTH, EAST, SOUTH, WEST = 0, 1, 2, 3


def test_shape_generation():

    for i in range(1, 25):
        for j in range(1, 25):
            rows = i
            cols = j

            maze = generation(rows, cols)
            rows_maze, cols_maze, _ = maze.shape

            assert rows_maze == rows
            assert cols_maze == cols


def test_wall_generation():

    for i in range(1, 25):
        for j in range(1, 25):
            rows = i
            cols = j

            maze = generation(rows, cols)

            for idx in range(0, i):

                assert maze[idx][0][WEST] == True
                assert maze[idx][-1][EAST] == True

            for idx in range(0, j):
                assert maze[0][idx][NORTH] == True
                assert maze[-1][idx][SOUTH] == True


# Проверки на идеальный лабиринт: нет циклов, есть связность
def test_maze_is_ideal_maze():

    for i in range(1, 25):
        for j in range(1, 25):

            # Проверка математикой, что нет циклов.
            rows = i
            cols = j
            maze = generation(rows, cols)

            # Меняем местами, где было True теперь False и наоборот, это позволит посчитать количество проходов с
            # помощью np
            total_passes = np.count_nonzero(~maze)

            # Количество рёбер (делим на 2 так как если у текущей ячейки есть стена, значит и у соседней ячейки есть стена)
            total_passes = total_passes // 2

            # Из теории графов: Для любого связного графа без циклов (дерева) количество ребер всегда
            # ровно на единицу меньше количества вершин.
            expected_passes = (rows * cols) - 1

            assert int(total_passes) == expected_passes

            # Проверка на связность с помощью BFS

            visited = np.full((rows, cols), False)
            queue = [(0, 0)]
            visited[0][0] = True

            while queue:
                r, c = queue.pop(0)
                for cell in NORTH, EAST, SOUTH, WEST:
                    ni = (cell == NORTH) * (r - 1) + (cell == SOUTH) * (r + 1) + (cell == WEST) * r + (cell == EAST) * r
                    nj = (cell == NORTH) * c + (cell == SOUTH) * c + (cell == WEST) * (c - 1) + (cell == EAST) * (c + 1)

                    if (0 <= ni < rows) and (0 <= nj < cols) and not maze[r][c][cell] and not visited[ni][nj]:
                        visited[ni][nj] = True
                        queue.append((ni, nj))

            visited_count = np.count_nonzero(visited)
            total_cells = rows * cols

            assert total_cells == int(visited_count)


def test_maze_decide_by_DFS():

    for i in range(1, 25):
        for j in range(1, 25):

            rows = i
            cols = j
            maze = generation(rows, cols)

            visited = np.full((rows, cols), False)
            maze_path = [(0, 0)]
            maze_path = search_path(0, 0, maze, visited, rows, cols, maze_path)

            assert maze_path is not None
