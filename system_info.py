import os
import platform
import socket
import urllib.request
from datetime import datetime

import psutil

from utils import (
    format_bytes,
    format_uptime,
    progress_bar
)

from logger import get_logger


log = get_logger("system_info")


def show_system_info():
    print("\n=== ОС ===")

    print(
        "Система:",
        platform.system(),
        platform.release()
    )

    print(
        "Версия:",
        platform.version()
    )

    print(
        "Архитектура:",
        platform.architecture()[0]
    )

    print(
        "Имя ПК:",
        socket.gethostname()
    )

    try:
        print(
            "Пользователь:",
            os.getlogin()
        )
    except Exception:
        print("Пользователь: Unknown")

    boot = datetime.fromtimestamp(
        psutil.boot_time()
    )

    uptime = (
        datetime.now() - boot
    ).total_seconds()

    print(
        "Аптайм:",
        format_uptime(uptime)
    )

    print("\n=== CPU ===")

    print(
        "Ядер:",
        psutil.cpu_count(False)
    )

    print(
        "Потоков:",
        psutil.cpu_count(True)
    )

    cpu = psutil.cpu_percent(1)

    print(
        "CPU:",
        progress_bar(cpu)
    )

    print("\n=== RAM ===")

    ram = psutil.virtual_memory()

    print(
        "Всего:",
        format_bytes(ram.total)
    )

    print(
        "Используется:",
        format_bytes(ram.used)
    )

    print(
        "RAM:",
        progress_bar(ram.percent)
    )

    print("\n=== СЕТЬ ===")

    try:
        ip = urllib.request.urlopen(
            "https://api.ipify.org"
        ).read().decode()

        print("Внешний IP:", ip)

    except Exception:
        print("Нет интернета")

    log.info(
        "Просмотр информации о системе"
    )


def run():
    show_system_info()
