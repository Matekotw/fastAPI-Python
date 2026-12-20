from fastapi import status
from fastapi.testclient import TestClient
from sqlalchemy import text

from ..main import app
from ..models import Users
from ..routers.auth import bcrypt_context
from ..routers.users import get_current_user, get_db
from .test_todos import TestingSessionLocal, engine, override_get_current_user, override_get_db

app.dependency_overrides[get_db] = override_get_db
app.dependency_overrides[get_current_user] = override_get_current_user

client = TestClient(app)


def add_user():
    db = TestingSessionLocal()
    db.add(Users(id=1, username='kamiltest', email='kamil@example.com', first_name='Kamil',
                 last_name='Test', hashed_password=bcrypt_context.hash('old-password'),
                 role='admin', phone_number='111222333'))
    db.commit()


def teardown_function():
    with engine.connect() as connection:
        connection.execute(text("DELETE FROM users;"))
        connection.commit()


def test_change_password():
    add_user()
    response = client.put('/user/password', json={'password': 'old-password', 'new_password': 'new-password'})
    assert response.status_code == status.HTTP_204_NO_CONTENT

    user = TestingSessionLocal().query(Users).filter(Users.id == 1).first()
    assert bcrypt_context.verify('new-password', user.hashed_password)


def test_change_password_with_wrong_old_password():
    add_user()
    response = client.put('/user/password', json={'password': 'wrong', 'new_password': 'new-password'})
    assert response.status_code == status.HTTP_401_UNAUTHORIZED
