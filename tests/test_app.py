import os
import sys

import pytest

sys.path.insert(0, os.path.dirname(os.path.dirname(os.path.abspath(__file__))))
from app import app  # noqa: E402


@pytest.fixture
def client():
    return app.test_client()


def sign_in(client, username, password, role):
    return client.post("/login", data={"username": username, "password": password, "login_type": role}, follow_redirects=True)


def test_home_needs_login(client):
    assert client.get("/").location == "/login"


@pytest.mark.parametrize("username,password,role", [("student1", "password1", "student"), ("teacher1", "password2", "teacher")])
def test_login_and_logout(client, username, password, role):
    page = sign_in(client, username, password, role)
    assert f"Welcome, {username}" in page.text and role in page.text
    client.get("/logout")
    assert client.get("/").status_code == 302


@pytest.mark.parametrize("username,password,role", [("student1", "wrong", "student"), ("student1", "password1", "teacher"), ("nobody", "", "student")])
def test_bad_login_shows_a_message(client, username, password, role):
    page = sign_in(client, username, password, role)
    assert page.status_code == 401 and "Wrong username or password" in page.text
