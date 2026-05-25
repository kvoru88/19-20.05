import time
import threading
import subprocess

from utils import print_table


tasks = {}


def add_task(
    name,
    command,
    delay
):
    def worker():
        time.sleep(delay)

        result = subprocess.run(
            command,
            shell=True,
            capture_output=True,
            text=True
        )

        tasks[name]["output"] = (
            result.stdout
        )

        tasks[name]["status"] = (
            "done"
        )

    tasks[name] = {
        "command": command,
        "status": "waiting",
        "output": ""
    }

    thread = threading.Thread(
        target=worker
    )

    thread.start()


def list_tasks():
    rows = []

    for name, task in tasks.items():
        rows.append([
            name,
            task["command"],
            task["status"]
        ])

    print_table(
        ["NAME", "COMMAND", "STATUS"],
        rows
    )


def show_task_output(name):
    if name in tasks:
        print(
            tasks[name]["output"]
        )
