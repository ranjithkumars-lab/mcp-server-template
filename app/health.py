from enum import Enum

class HealthState(Enum):
    LIVENESS = "liveness"
    READINESS = "readiness"
    STARTUP = "startup"
    DEPENDENCY = "dependency"

class HealthCheck:
    def __init__(self):
        self.states = {
            HealthState.LIVENESS: True,
            HealthState.READINESS: False,
            HealthState.STARTUP: False,
            HealthState.DEPENDENCY: False,
        }

    def set_state(self, state: HealthState, value: bool):
        self.states[state] = value
        
    def is_healthy(self) -> bool:
        return all(self.states.values())
