import os
import signal
import platform
from datetime import datetime

import psutil

from utils import (
    print_table,
    confirm
)

from logger import get_logger


log = get_logger("process_manager")


def list_processes():
    rows = []

    for proc in psutil.process_iter([
        "pid",
        "name",
        "status",
        "cpu_percent",
        "memory_info",
        "username",
        "create_time"
    ]):

        try:
            rows.append([
                proc.info["pid"],
                proc.info["name"],
                proc.info["status"],
                proc.info["cpu_percent"],
                round(
                    proc.info[
                        "memory_info"
                    ].rss / 1024 / 1024,
                    2
                ),
                proc.info["username"]
            ])

        except Exception:
            pass

    print_table(
        [
            "PID",
            "NAME",
            "STATUS",
            "CPU",
            "RAM MB",
            "USER"
        ],
        rows
    )


def find_by_name(name):
    rows = []

    for proc in psutil.process_iter([
        "pid",
        "name"
    ]):

        try:
            if name.lower() in (
                proc.info["name"] or ""
            ).lower():

                rows.append([
                    proc.info["pid"],
                    proc.info["name"]
                ])

        except Exception:
            pass

    print_table(
        ["PID", "NAME"],
        rows
    )


def process_details(pid):
    try:
        proc = psutil.Process(pid)

        print(
            "Имя:",
            proc.name()
        )

        print(
            "EXE:",
            proc.exe()
        )

        print(
            "Статус:",
            proc.status()
        )

    except Exception as e:
        print(e)


def kill_process(pid):
    try:
        if pid == os.getpid():
            print("Нельзя завершить себя")
            return

        proc = psutil.Process(pid)

        if confirm(
            f"Завершить {proc.name()}?"
        ):
            proc.terminate()

            print("Процесс завершён")

            log.info(
                f"Завершён PID={pid}"
            )

    except Exception as e:
        print(e)


def run():
    while True:
        print("\n=== Менеджер процессов ===")
        print("1. Список процессов")
        print("2. Найти процесс")
        print("3. Детали процесса")
        print("4. Завершить процесс")
        print("0. Назад")

        choice = input("Выбор: ")

        if choice == "1":
            list_processes()

        elif choice == "2":
            name = input(
                "Имя процесса: "
            )

            find_by_name(name)

        elif choice == "3":
            try:
                pid = int(
                    input("PID: ")
                )

                process_details(pid)

            except ValueError:
                print("Ошибка PID")

        elif choice == "4":
            try:
                pid = int(
                    input("PID: ")
                )

                kill_process(pid)

            except ValueError:
                print("Ошибка PID")

        elif choice == "0":
            break

        else:
            print("Неверный ввод")
