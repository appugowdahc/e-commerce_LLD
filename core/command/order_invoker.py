from typing import List
from core.command.command_interface import Command

class OrderCommandInvoker:
    def __init__(self):
        self.history: List[Command] = []

    def execute_command(self, command: Command):
        command.execute()
        self.history.append(command)

    def show_history(self):
        print(f"\n Command History: {len(self.history)} command(s) executed.")
        for idx, cmd in enumerate(self.history, 1):
            print(f"{idx}. {cmd.__class__.__name__}")
