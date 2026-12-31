from demo_controller.controller import (
    ControllerState,
    EmbeddedController,
)


def test_controller_initializes_in_idle() -> None:
    controller = EmbeddedController()

    assert controller.get_state() == ControllerState.IDLE