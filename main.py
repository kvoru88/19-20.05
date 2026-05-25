import os
import platform

from logger import (
    get_logger,
    show_logs
)

from system_info import run as system_info_run
from process_manager import run as process_manager_run
from file_manager import run as file_manager_run
from resource_monitor import start_monitor
from task_scheduler import (
    add_task,
    list_tasks,
    show_task_output
)


log = get_logger("main")


def header():
    print("╔══════════════════════════════╗")
    print("║       OS Manager v1.0       ║")

    try:
        user = os.getlogin()
    except Exception:
        user = "Unknown"

    print(
        f"║ Пользователь: {user:<13}║"
    )

    print(
        f"║ ОС: "
        f"{platform.system():<22}║"
    )

    print("╚══════════════════════════════╝")


def scheduler_menu():
    while True:
        print("\n=== Планировщик ===")
        print("1. Добавить задачу")
        print("2. Список задач")
        print("3. Вывод задачи")
        print("0. Назад")

        choice = input("Выбор: ")

        if choice == "1":
            name = input("Имя: ")
            cmd = input("Команда: ")
            delay = int(
                input("Задержка: ")
            )

            add_task(
                name,
                cmd,
                delay
            )

        elif choice == "2":
            list_tasks()

        elif choice == "3":
            name = input("Имя: ")
            show_task_output(name)

        elif choice == "0":
            break


def main():
    log.info("Старт программы")

    while True:
        header()

        print("\n1. Информация о системе")
        print("2. Менеджер процессов")
        print("3. Файловый менеджер")
        print("4. Мониторинг")
        print("5. Планировщик")
        print("6. Логи")
        print("0. Выход")

        choice = input(
            "\nВыбор: "
        )

        if choice == "1":
            system_info_run()

        elif choice == "2":
            process_manager_run()

        elif choice == "3":
            file_manager_run()

        elif choice == "4":
            start_monitor()

        elif choice == "5":
            scheduler_menu()

        elif choice == "6":
            show_logs()

        elif choice == "0":
            break

        else:
            print("Неверный ввод")


if __name__ == "__main__":
    main()
