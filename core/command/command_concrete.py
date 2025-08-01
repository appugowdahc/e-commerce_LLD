from core.command.command_interface import Command

class CancelOrderCommand(Command):
    def __init__(self, order_id):
        self.order_id = order_id

    def execute(self):
        print(f" Cancelling order {self.order_id}.")


class RefundOrderCommand(Command):
    def __init__(self, order_id, amount):
        self.order_id = order_id
        self.amount = amount

    def execute(self):
        print(f" Refunding ₹{self.amount} for order {self.order_id}.")


class ReorderCommand(Command):
    def __init__(self, order_id):
        self.order_id = order_id

    def execute(self):
        print(f" Reordering order {self.order_id}.")
