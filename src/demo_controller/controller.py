from enum import Enum


class ControllerState(Enum):
    IDLE = "IDLE"
    RUNNING = "RUNNING"
    FAULT = "FAULT"


class ControllerCommand(Enum):
    START = "START"
    STOP = "STOP"
    INJECT_FAULT = "INJECT_FAULT"
    RESET = "RESET"


class EmbeddedController:

    _TRANSITIONS = {
        (ControllerState.IDLE, ControllerCommand.START):
            ControllerState.RUNNING,

        (ControllerState.RUNNING, ControllerCommand.STOP):
            ControllerState.IDLE,

        (ControllerState.RUNNING, ControllerCommand.INJECT_FAULT):
            ControllerState.FAULT,

        (ControllerState.FAULT, ControllerCommand.RESET):
            ControllerState.IDLE,
    }

    def __init__(self) -> None:
        self._state = ControllerState.IDLE

    def get_state(self) -> ControllerState:
        return self._state

    def send_command(self, command: ControllerCommand) -> bool:
        transition = (self._state, command)

        if transition not in self._TRANSITIONS:
            return False

        self._state = self._TRANSITIONS[transition]

        return True