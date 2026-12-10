"""Rate limit por IP do cliente atrás do proxy do Render (X-Forwarded-For)."""
import pytest
from fastapi.testclient import TestClient

import src.main as main
from src.main import app, limiter

client = TestClient(app)


@pytest.fixture
def behind_render(monkeypatch):
    """Simula produção no Render: um proxy confiável acrescenta o IP real ao X-Forwarded-For."""
    monkeypatch.setattr(main, "TRUSTED_PROXY_HOPS", 1)
    limiter.reset()
    yield
    limiter.reset()


def get_quotes(xff):
    return client.get("/quotes", headers={"X-Forwarded-For": xff}).status_code


def test_spoofed_prefix_does_not_bypass_limit(behind_render):
    # O cliente troca o X-Forwarded-For a cada chamada; o Render acrescenta sempre o mesmo IP real no fim
    codes = [get_quotes(f"203.0.113.{i}, 198.51.100.7") for i in range(12)]
    assert codes[:10] == [200] * 10
    assert codes[10:] == [429, 429]


def test_different_clients_have_separate_limits(behind_render):
    assert [get_quotes("198.51.100.1") for _ in range(11)][-1] == 429
    assert get_quotes("198.51.100.2") == 200


def test_without_proxy_uses_connection_ip(monkeypatch):
    monkeypatch.setattr(main, "TRUSTED_PROXY_HOPS", 0)
    limiter.reset()
    try:
        # Fora do Render o cabeçalho é ignorado: todas as chamadas vêm do mesmo cliente de teste
        codes = [get_quotes(f"203.0.113.{i}") for i in range(11)]
        assert codes[-1] == 429
    finally:
        limiter.reset()
