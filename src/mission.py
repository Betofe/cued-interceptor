from enum import Enum


class MissionState(Enum):
    IDLE = 1
    TAKING_OFF = 2
    GOING_TO_TARGET = 3
    RETURNING = 4
    LANDING = 5
    DONE = 6


class Event(Enum):
    START = 1
    ALTITUDE_REACHED = 2
    TARGET_REACHED = 3
    HOME_REACHED = 4
    LANDED = 5
    BATTERY_RETURN = 6
    BATTERY_LAND = 7
    POSITION_LOST = 8


TRANSITIONS = {
    (MissionState.IDLE, Event.START): MissionState.TAKING_OFF,
    (MissionState.TAKING_OFF, Event.ALTITUDE_REACHED): MissionState.GOING_TO_TARGET,
    (MissionState.GOING_TO_TARGET, Event.TARGET_REACHED): MissionState.RETURNING,
    (MissionState.RETURNING, Event.HOME_REACHED): MissionState.LANDING,
    (MissionState.LANDING, Event.LANDED): MissionState.DONE,
    (MissionState.TAKING_OFF, Event.BATTERY_RETURN): MissionState.RETURNING,
    (MissionState.GOING_TO_TARGET, Event.BATTERY_RETURN): MissionState.RETURNING,
    (MissionState.TAKING_OFF, Event.BATTERY_LAND): MissionState.LANDING,
    (MissionState.GOING_TO_TARGET, Event.BATTERY_LAND): MissionState.LANDING,
    (MissionState.RETURNING, Event.BATTERY_LAND): MissionState.LANDING,
    (MissionState.TAKING_OFF, Event.POSITION_LOST): MissionState.LANDING,
    (MissionState.GOING_TO_TARGET, Event.POSITION_LOST): MissionState.LANDING,
    (MissionState.RETURNING, Event.POSITION_LOST): MissionState.LANDING,
}


def next_state(state, event):
    return TRANSITIONS.get((state, event), state)
