def test_login_success(client):
    response = client.post(
        "/auth/login",
        json={
            "email": "admin@test.com",
            "password": "TestPassword123!",
        },
    )

    assert response.status_code == 200

    data = response.json()

    assert "access_token" in data
    assert "refresh_token" in data
    assert data["token_type"] == "bearer"


def test_login_wrong_password(client):
    response = client.post(
        "/auth/login",
        json={
            "email": "admin@test.com",
            "password": "WrongPassword123!",
        },
    )


def test_protected_route_without_token(client):
    response = client.get("/users/")

    assert response.status_code == 401


def test_protected_router_with_access_token(client):
    login_response = client.post(
        "/auth/login",
        json={
            "email": "admin@test.com",
            "password": "TestPassword123!",
        },
    )

    access_token = login_response.json()["access_token"]

    response = client.get(
        "/users/",
        headers={"Authorization": f"Bearer {access_token}"},
    )

    assert response.status_code == 200
