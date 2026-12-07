def get_auth_headers(client):
    client.post(
        "/auth/register",
        json={
            "name": "Test User",
            "email": "test@example.com",
            "password": "Password@123"
        }
    )

    login_response = client.post(
        "/auth/login",
        data={
            "username": "test@example.com",
            "password": "Password@123"
        }
    )

    token = login_response.json()["access_token"]
    return {
        "Authorization": f"Bearer {token}"
    }



def test_get_current_user(client):
    header = get_auth_headers(client)

    response = client.get(
        "/users/me",
        headers=header
    )

    assert response.status_code == 200
    assert response.json()["email"] == "test@example.com"



def test_update_profile(client):
    header = get_auth_headers(client)

    response = client.put(
        "/users/me",
        headers=header,
        json={
            "name": "Updated User"
        }
    )

    assert response.status_code == 200
    assert response.json()["name"] == "Updated User"



def test_delete_account(client):
    header = get_auth_headers(client)

    response = client.delete(
        "/users/me",
        headers=header
    )

    assert response.status_code == 204


def test_unauthorized_access(client):
    response = client.get("/users/me")
    assert response.status_code == 401
