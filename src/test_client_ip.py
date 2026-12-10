"""Rate limit por IP do cliente atrás do proxy do Render (X-Forwarded-For)."""
import pytest
from fastapi.testclient import TestClient

import src.main as main
from src.main import app, limiter

client = TestClient(app)


@pytest.fixture
def behind_render(monkeypatch):
    """Simula produção no Render: cadeia "<cliente>, <Cloudflare>, <proxy interno>" no fim do X-Forwarded-For."""
    monkeypatch.setattr(main, "TRUSTED_PROXY_HOPS", 3)
    limiter.reset()
    yield
    limiter.reset()


def get_quotes(xff):
    return client.get("/quotes", headers={"X-Forwarded-For": xff}).status_code


def render_chain(client_ip, spoofed="", internal="10.0.0.1"):
    """X-Forwarded-For como chega no Render; o IP interno varia entre requisições."""
    prefix = f"{spoofed}," if spoofed else ""
    return f"{prefix}{client_ip}, 172.68.0.1, {internal}"


def test_spoofed_prefix_does_not_bypass_limit(behind_render):
    # O cliente troca o X-Forwarded-For a cada chamada e o proxy interno muda; o IP real é o mesmo
    codes = [get_quotes(render_chain("198.51.100.7", spoofed=f"203.0.113.{i}", internal=f"10.0.0.{i}")) for i in range(12)]
    assert codes[:10] == [200] * 10
    assert codes[10:] == [429, 429]


def test_different_clients_have_separate_limits(behind_render):
    assert [get_quotes(render_chain("198.51.100.1")) for _ in range(11)][-1] == 429
    assert get_quotes(render_chain("198.51.100.2")) == 200


def test_without_proxy_uses_connection_ip(monkeypatch):
    monkeypatch.setattr(main, "TRUSTED_PROXY_HOPS", 0)
    limiter.reset()
    try:
        # Fora do Render o cabeçalho é ignorado: todas as chamadas vêm do mesmo cliente de teste
        codes = [get_quotes(f"203.0.113.{i}") for i in range(11)]
        assert codes[-1] == 429
    finally:
        limiter.reset()
