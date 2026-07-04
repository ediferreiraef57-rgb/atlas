import shutil
import subprocess


def handle(command: str):
    command = command.lower()

    if command in ("abrir navegador", "abrir brave"):
        if shutil.which("brave-browser"):
            subprocess.Popen(["brave-browser"])
            return True, "Abrindo o Brave."

        return True, "Brave não está instalado."

    return False, ""