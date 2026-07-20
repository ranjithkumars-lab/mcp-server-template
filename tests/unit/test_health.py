from app.health import HealthCheck, HealthState

def test_health_check_initialization():
    health = HealthCheck()
    assert health.states[HealthState.LIVENESS] is True
    assert health.states[HealthState.READINESS] is False
    assert health.is_healthy() is False

def test_health_check_state_update():
    health = HealthCheck()
    health.set_state(HealthState.READINESS, True)
    health.set_state(HealthState.STARTUP, True)
    health.set_state(HealthState.DEPENDENCY, True)
    
    assert health.states[HealthState.READINESS] is True
    assert health.is_healthy() is True
