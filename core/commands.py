import shutil
import subprocess


def open_program(program: str, name: str) -> str:
    if shutil.which(program):
        subprocess.Popen([program])
        return f"Abrindo {name}."

    return f"{name} não está instalado."


def execute(command: str) -> str:
    command = command.lower().strip()

    commands = {
        "olá": lambda: "Olá, Edilson! Como posso ajudar?",
        "ola": lambda: "Olá, Edilson! Como posso ajudar?",
        "abrir brave": lambda: open_program("brave-browser", "Brave"),
        "abrir navegador": lambda: open_program("brave-browser", "Brave"),
        "abrir terminal": lambda: open_program("gnome-terminal", "Terminal"),
        "sair": lambda: "Encerrando.",
    }

    action = commands.get(command)

    if action:
        return action()

    return "Não entendi esse comando."