import pytest
import sqlite3
import os
from registration.registration import create_db, add_user, authenticate_user, display_users

@pytest.fixture(scope="module")
def setup_database():
    create_db()
    yield
    os.remove('users.db')

def test_add_new_user(setup_database):
    assert add_user('testuser', 'test@mail.com', 'pass123') == True, "Новый пользователь должен добавиться"

def test_add_existing_user(setup_database):
    add_user('user1', 'user1@mail.com', 'pass')
    assert add_user('user1', 'other@mail.com', 'other') == False, "Нельзя добавить пользователя с существующим логином"

def test_authenticate_valid_user(setup_database):
    add_user('validuser', 'valid@mail.com', 'correctpass')
    assert authenticate_user('validuser', 'correctpass') == True, "Правильные логин и пароль должны дать доступ"

def test_authenticate_nonexistent_user(setup_database):
    assert authenticate_user('fakeuser', 'anypass') == False, "Несуществующий пользователь не должен войти"

def test_authenticate_wrong_password(setup_database):
    add_user('userpass', 'pass@mail.com', 'realpass')
    assert authenticate_user('userpass', 'wrongpass') == False, "Неверный пароль не должен дать доступ"