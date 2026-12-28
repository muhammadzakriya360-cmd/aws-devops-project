import pytest

from app import create_app


@pytest.fixture
def app():
    application = create_app("testing")
    yield application


@pytest.fixture
def client(app):
    return app.test_client()


def test_inventory_application_starts(app):
    assert app is not None
    assert app.config["TESTING"] is True


def test_homepage_redirects_to_login(client):
    response = client.get("/")

    assert response.status_code == 302
    assert "login" in response.headers["Location"].lower()


def test_dashboard_requires_authentication(client):
    response = client.get("/dashboard")

    assert response.status_code == 302
    assert "login" in response.headers["Location"].lower()
