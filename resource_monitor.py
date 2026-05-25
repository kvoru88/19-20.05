import os
import threading

import psutil

from utils import progress_bar


stop_event = threading.Event()


def monitor_loop(interval):
    while not stop_event.is_set():
        os.system(
            "cls"
            if os.name == "nt"
            else "clear"
        )

        cpu = psutil.cpu_percent()

        ram = psutil.virtual_memory()

        print(
            "CPU:",
            progress_bar(cpu)
        )

        print(
            "RAM:",
            progress_bar(ram.percent)
        )

        stop_event.wait(interval)


def start_monitor(interval=2):
    stop_event.clear()

    thread = threading.Thread(
        target=monitor_loop,
        args=(interval,)
    )

    thread.start()

    input(
        "Нажмите Enter "
        "для остановки"
    )

    stop_event.set()

    thread.join()
