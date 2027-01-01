import pytest

from demo_controller.controller import (
    ControllerState,
    ControllerCommand,
    EmbeddedController,
)


def test_controller_initializes_in_idle() -> None:
    controller = EmbeddedController()

    assert controller.get_state() == ControllerState.IDLE


def create_controller_in_state(
    initial_state: ControllerState,
) -> EmbeddedController:

    controller = EmbeddedController()

    if initial_state in (
        ControllerState.RUNNING,
        ControllerState.FAULT,
    ):
        assert controller.send_command(
            ControllerCommand.START
        ) is True

    if initial_state == ControllerState.FAULT:
        assert controller.send_command(
            ControllerCommand.INJECT_FAULT
        ) is True

    assert controller.get_state() == initial_state

    return controller

@pytest.mark.parametrize(
    "initial_state, command, expected_state",
    [
        (
            ControllerState.IDLE,
            ControllerCommand.START,
            ControllerState.RUNNING,
        ),
        (
            ControllerState.RUNNING,
            ControllerCommand.STOP,
            ControllerState.IDLE,
        ),
        (
            ControllerState.RUNNING,
            ControllerCommand.INJECT_FAULT,
            ControllerState.FAULT,
        ),
        (
            ControllerState.FAULT,
            ControllerCommand.RESET,
            ControllerState.IDLE,
        ),
    ],
)
def test_valid_transition(
    initial_state: ControllerState,
    command: ControllerCommand,
    expected_state: ControllerState,
) -> None:

    controller = create_controller_in_state(initial_state)

    result = controller.send_command(command)

    assert result is True
    assert controller.get_state() == expected_state


@pytest.mark.parametrize(
    "initial_state, command",
    [
        (ControllerState.IDLE, ControllerCommand.STOP),
        (ControllerState.IDLE, ControllerCommand.INJECT_FAULT),
        (ControllerState.IDLE, ControllerCommand.RESET),
        (ControllerState.RUNNING, ControllerCommand.START),
        (ControllerState.RUNNING, ControllerCommand.RESET),
        (ControllerState.FAULT, ControllerCommand.START),
        (ControllerState.FAULT, ControllerCommand.STOP),
        (ControllerState.FAULT, ControllerCommand.INJECT_FAULT),
    ],
)
def test_invalid_transition(
    initial_state: ControllerState,
    command: ControllerCommand,
) -> None:

    controller = create_controller_in_state(initial_state)

    result = controller.send_command(command)

    assert result is False
    assert controller.get_state() == initial_state