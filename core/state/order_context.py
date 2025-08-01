from core.state.order_state import OrderState, CreatedState

class OrderContext:
    def __init__(self):
        self.state: OrderState = CreatedState()
        print(" Order created. Initial state: CREATED")

    def set_state(self, state: OrderState):
        self.state = state

    def proceed(self):
        self.state.proceed(self)

    def cancel(self):
        self.state.cancel(self)
