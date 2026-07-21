import app as demo_app


def test_root_returns_demo_greeting():
    client = demo_app.app.test_client()

    response = client.get("/")

    assert response.status_code == 200
    assert response.get_data(as_text=True) == "Hello, World! (Demo Python App)"


def test_fetch_uses_requested_url_and_reports_response_size(monkeypatch):
    requested = {}

    class Response:
        text = "hello"

    def fake_get(url, timeout):
        requested["url"] = url
        requested["timeout"] = timeout
        return Response()

    monkeypatch.setattr(demo_app.requests, "get", fake_get)
    client = demo_app.app.test_client()

    response = client.get("/fetch?url=https://example.test/data")

    assert response.status_code == 200
    assert response.get_data(as_text=True) == (
        "Fetched 5 bytes from https://example.test/data"
    )
    assert requested == {"url": "https://example.test/data", "timeout": 5}


def test_fetch_uses_default_url_and_returns_request_errors(monkeypatch):
    def fake_get(url, timeout):
        assert url == "http://example.com"
        assert timeout == 5
        raise RuntimeError("connection unavailable")

    monkeypatch.setattr(demo_app.requests, "get", fake_get)
    client = demo_app.app.test_client()

    response = client.get("/fetch")

    assert response.status_code == 200
    assert response.get_data(as_text=True) == "Error fetching: connection unavailable"
