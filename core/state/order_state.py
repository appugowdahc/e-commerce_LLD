from abc import ABC, abstractmethod

class OrderState(ABC):
    @abstractmethod
    def proceed(self, context):
        pass

    @abstractmethod
    def cancel(self, context):
        pass


class CreatedState(OrderState):
    def proceed(self, context):
        print(" Order moved to PLACED state.")
        context.set_state(PlacedState())

    def cancel(self, context):
        print(" Order cancelled from CREATED state.")
        context.set_state(CancelledState())


class PlacedState(OrderState):
    def proceed(self, context):
        print(" Order moved to SHIPPED state.")
        context.set_state(ShippedState())

    def cancel(self, context):
        print(" Order cancelled from PLACED state.")
        context.set_state(CancelledState())


class ShippedState(OrderState):
    def proceed(self, context):
        print(" Order delivered!")
        context.set_state(DeliveredState())

    def cancel(self, context):
        print(" Cannot cancel order after it has been shipped.")


class DeliveredState(OrderState):
    def proceed(self, context):
        print(" Order already delivered. No further state.")

    def cancel(self, context):
        print(" Cannot cancel a delivered order.")


class CancelledState(OrderState):
    def proceed(self, context):
        print(" Cannot proceed, order is already cancelled.")

    def cancel(self, context):
        print(" Order already cancelled.")
