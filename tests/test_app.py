from app import app


def test_login_page_loads():
    app.config["SECRET_KEY"] = "test-secret"
    app.config["TESTING"] = True
    client = app.test_client()
    response = client.get("/login")
    assert response.status_code == 200