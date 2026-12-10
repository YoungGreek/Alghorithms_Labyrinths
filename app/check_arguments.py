"""
Модуль отвечает за проверку аргументов командной строки
"""


from pathlib import Path


def check_arguments(arguments) -> bool:
    """
    Функция отвечает за проверку аргументов полученных из командной строки

    Args:
        arguments: аргументы полученные из командной строки
    Returns:
        True, если нет ошибок и False, если ошибки есть
    """
    if arguments.load:
        try:
            with open(arguments.load, "r"):
                pass

        except FileNotFoundError:
            print("\nНе удалось найти файл для загрузки лабиринта. "
                  "Проверьте путь и попробуйте снова.")
            return False

        if Path(arguments.load).suffix.lower() != ".txt":
            print("\nДля загрузки лабиринта необходимо указать файл формата .txt")
            return False

    if arguments.save_text_maze:
        if not Path(arguments.save_text_maze).parent.is_dir():
            print("\nНе удалось открыть папку для сохранения лабиринта в текстовом формате."
                  " Проверьте путь и попробуйте снова.")
            return False
        if not Path(arguments.save_text_maze).suffix.lower() == ".txt":
            print("\n(stm) Укажите файл формата .txt. И повторите попытку")
            return False

    if arguments.save_img_maze:
        if not Path(arguments.save_img_maze).parent.is_dir():
            print("\nНе удалось открыть папку для сохранения картинки лабиринта. "
                  "Проверьте путь и попробуйте снова.")
            return False
        if not (Path(arguments.save_img_maze).suffix.lower() == ".png"
                or Path(arguments.save_img_maze).suffix.lower() == ".jpg"):
            print("\n(sim) Укажите файл формата .png или .jpg. И повторите попытку")
            return False

    if arguments.save_decided_maze:
        if not Path(arguments.save_decided_maze).parent.is_dir():
            print("\nНе удалось открыть папку для сохранения решённого лабиринта."
                  " Проверьте путь и попробуйте снова.")
            return False
        if not (Path(arguments.save_decided_maze).suffix.lower() == ".png"
                or Path(arguments.save_decided_maze).suffix.lower() == ".jpg"):
            print("\n(sdm) Укажите файл формата .png или .jpg. И повторите попытку")
            return False

    return True
