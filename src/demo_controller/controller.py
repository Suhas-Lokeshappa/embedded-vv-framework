from enum import Enum


class ControllerState(Enum):
    IDLE = "IDLE"
    RUNNING = "RUNNING"
    FAULT = "FAULT"


class EmbeddedController:
    def __init__(self) -> None:
        self._state = ControllerState.IDLE

    def get_state(self) -> ControllerState:
        return self._state