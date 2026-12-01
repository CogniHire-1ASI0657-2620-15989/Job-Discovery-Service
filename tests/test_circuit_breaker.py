from app.infrastructure.providers.circuit_breaker import CircuitBreaker


def test_circuit_breaker_allows_requests_again_after_recovery_window(monkeypatch):
    now = {"seconds": 1000.0}
    monkeypatch.setattr(
        "app.infrastructure.providers.circuit_breaker.time.monotonic",
        lambda: now["seconds"],
    )
    breaker = CircuitBreaker(failure_threshold=1, recovery_seconds=30.0)

    breaker.record_failure()
    assert breaker.allow_request() is False

    now["seconds"] += 30.0
    assert breaker.allow_request() is True
