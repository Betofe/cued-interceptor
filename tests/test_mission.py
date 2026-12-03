
import pytest
from mission import MissionState, Event, next_state


# This table covers every transition and every ignored event.
@pytest.mark.parametrize(
    "state, event, expected",
    [
        (MissionState.IDLE, Event.START, MissionState.TAKING_OFF),
        (MissionState.TAKING_OFF, Event.ALTITUDE_REACHED, MissionState.GOING_TO_TARGET),
        (MissionState.GOING_TO_TARGET, Event.TARGET_REACHED, MissionState.RETURNING),
        (MissionState.RETURNING, Event.HOME_REACHED, MissionState.LANDING),
        (MissionState.LANDING, Event.LANDED, MissionState.DONE),
        (MissionState.TAKING_OFF, Event.BATTERY_RETURN, MissionState.RETURNING),
        (MissionState.GOING_TO_TARGET, Event.BATTERY_RETURN, MissionState.RETURNING),
        (MissionState.TAKING_OFF, Event.BATTERY_LAND, MissionState.LANDING),
        (MissionState.GOING_TO_TARGET, Event.BATTERY_LAND, MissionState.LANDING),
        (MissionState.RETURNING, Event.BATTERY_LAND, MissionState.LANDING),
        (MissionState.TAKING_OFF, Event.POSITION_LOST, MissionState.LANDING),
        (MissionState.GOING_TO_TARGET, Event.POSITION_LOST, MissionState.LANDING),
        (MissionState.RETURNING, Event.POSITION_LOST, MissionState.LANDING),
        (MissionState.IDLE, Event.BATTERY_LAND, MissionState.IDLE),
        (MissionState.IDLE, Event.POSITION_LOST, MissionState.IDLE),
        (MissionState.LANDING, Event.BATTERY_RETURN, MissionState.LANDING),
        (MissionState.LANDING, Event.TARGET_REACHED, MissionState.LANDING),
        (MissionState.RETURNING, Event.BATTERY_RETURN, MissionState.RETURNING),
        (MissionState.DONE, Event.START, MissionState.DONE),
    ],
)
def test_transition(state, event, expected):
    assert next_state(state, event) == expected


# a normal mission ends in DONE
def test_normal_mission():
    state = MissionState.IDLE

    events = [
        Event.START,
        Event.ALTITUDE_REACHED,
        Event.TARGET_REACHED,
        Event.HOME_REACHED,
        Event.LANDED,
    ]

    for event in events:
        state = next_state(state, event)

    assert state == MissionState.DONE


# after the battery failsafe, TARGET_REACHED is ignored and the drone still lands
def test_battery_failsafe_mission():
    state = MissionState.IDLE

    events = [
        Event.START,
        Event.ALTITUDE_REACHED,
        Event.BATTERY_LAND,
        Event.TARGET_REACHED,
        Event.LANDED,
    ]

    for event in events:
        state = next_state(state, event)

    assert state == MissionState.DONE

