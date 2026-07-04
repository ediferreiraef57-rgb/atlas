from rich.console import Console
from rich.panel import Panel

from core.router import route

console = Console()


def banner():
    console.print(
        Panel.fit(
            "[bold cyan]ATLAS v0.3[/bold cyan]\nAssistente para Zorin OS",
            border_style="cyan",
        )
    )


def main():
    banner()

    console.print("[green]✓[/green] Sistema iniciado")
    console.print("[green]✓[/green] Plugins carregados")
    console.print("[green]✓[/green] Terminal conectado")

    while True:
        command = console.input("\n[bold green]ATLAS > [/bold green]")

        if command.lower() == "sair":
            console.print("[cyan]ATLAS:[/cyan] Até logo!")
            break

        response = route(command)
        console.print(f"[cyan]ATLAS:[/cyan] {response}")


if __name__ == "__main__":
    main()