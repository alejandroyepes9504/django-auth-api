import pytest
from django.urls import reverse
from rest_framework.test import APIClient
from django.contrib.auth import get_user_model

User = get_user_model()


@pytest.fixture
def client():
    return APIClient()


@pytest.fixture
def user_data():
    return {
        "email": "test@example.com",
        "username": "testuser",
        "first_name": "Test",
        "last_name": "User",
        "password": "StrongPass123!",
        "password2": "StrongPass123!",
    }


@pytest.fixture
def registered_user(db, user_data):
    user = User.objects.create_user(
        email=user_data["email"],
        username=user_data["username"],
        password=user_data["password"],
    )
    return user


@pytest.fixture
def auth_client(client, registered_user):
    response = client.post(reverse("login"), {
        "email": registered_user.email,
        "password": "StrongPass123!",
    })
    token = response.data["access"]
    client.credentials(HTTP_AUTHORIZATION=f"Bearer {token}")
    return client, registered_user


# ── Register ──────────────────────────────────────────────────────────────────

@pytest.mark.django_db
def test_register_success(client, user_data):
    response = client.post(reverse("register"), user_data)
    assert response.status_code == 201
    assert "tokens" in response.data
    assert response.data["user"]["email"] == user_data["email"]


@pytest.mark.django_db
def test_register_password_mismatch(client, user_data):
    user_data["password2"] = "WrongPassword!"
    response = client.post(reverse("register"), user_data)
    assert response.status_code == 400


@pytest.mark.django_db
def test_register_duplicate_email(client, user_data, registered_user):
    response = client.post(reverse("register"), user_data)
    assert response.status_code == 400


# ── Login ─────────────────────────────────────────────────────────────────────

@pytest.mark.django_db
def test_login_success(client, registered_user):
    response = client.post(reverse("login"), {
        "email": registered_user.email,
        "password": "StrongPass123!",
    })
    assert response.status_code == 200
    assert "access" in response.data
    assert "refresh" in response.data


@pytest.mark.django_db
def test_login_wrong_password(client, registered_user):
    response = client.post(reverse("login"), {
        "email": registered_user.email,
        "password": "wrongpassword",
    })
    assert response.status_code == 401


# ── Profile ───────────────────────────────────────────────────────────────────

@pytest.mark.django_db
def test_get_profile(auth_client):
    client, user = auth_client
    response = client.get(reverse("profile"))
    assert response.status_code == 200
    assert response.data["email"] == user.email


@pytest.mark.django_db
def test_profile_requires_auth(client):
    response = client.get(reverse("profile"))
    assert response.status_code == 401


@pytest.mark.django_db
def test_update_profile(auth_client):
    client, _ = auth_client
    response = client.patch(reverse("profile"), {"first_name": "Updated"})
    assert response.status_code == 200
    assert response.data["first_name"] == "Updated"


# ── Change Password ───────────────────────────────────────────────────────────

@pytest.mark.django_db
def test_change_password_success(auth_client):
    client, _ = auth_client
    response = client.put(reverse("change-password"), {
        "old_password": "StrongPass123!",
        "new_password": "NewStrongPass456!",
        "new_password2": "NewStrongPass456!",
    })
    assert response.status_code == 200


@pytest.mark.django_db
def test_change_password_wrong_old(auth_client):
    client, _ = auth_client
    response = client.put(reverse("change-password"), {
        "old_password": "WrongOld!",
        "new_password": "NewPass123!",
        "new_password2": "NewPass123!",
    })
    assert response.status_code == 400
