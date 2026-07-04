import platform
import psutil


def handle(command: str):
    command = command.lower()

    if command == "status":
        memoria = psutil.virtual_memory()

        texto = (
            f"Sistema: {platform.system()} {platform.release()}\n"
            f"CPU: {psutil.cpu_percent(interval=1)}%\n"
            f"RAM: {memoria.percent}% usada"
        )

        return True, texto

    return False, ""