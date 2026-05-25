from pathlib import Path

from utils import print_table

current_dir = Path.cwd()


def list_dir():
    rows = []

    for item in current_dir.iterdir():
        rows.append([
            item.name,
            "DIR" if item.is_dir() else "FILE"
        ])

    print_table(
        ["NAME", "TYPE"],
        rows
    )


def change_dir(path):
    global current_dir

    new_path = (
        current_dir / path
    ).resolve()

    if new_path.exists():
        current_dir = new_path

        print(
            "Текущая папка:",
            current_dir
        )

    else:
        print("Папка не найдена")


def show_tree(path=None, depth=2, level=0):
    if path is None:
        path = current_dir

    if depth < 0:
        return

    for item in Path(path).iterdir():
        print(
            " " * level * 4 +
            f"├── {item.name}"
        )

        if item.is_dir():
            show_tree(
                item,
                depth - 1,
                level + 1
            )


def run():
    while True:
        print("\n=== Файловый менеджер ===")
        print("1. Просмотр директории")
        print("2. Смена директории")
        print("3. Дерево папок")
        print("0. Назад")

        choice = input("Выбор: ")

        if choice == "1":
            list_dir()

        elif choice == "2":
            path = input("Путь: ")
            change_dir(path)

        elif choice == "3":
            show_tree()

        elif choice == "0":
            break

        else:
            print("Неверный ввод")
