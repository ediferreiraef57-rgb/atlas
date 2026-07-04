from plugins import browser
from plugins import system

PLUGINS = [
    browser,
    system,
]


def route(command: str):
    for plugin in PLUGINS:
        handled, response = plugin.handle(command)

        if handled:
            return response

    return "Não entendi esse comando."