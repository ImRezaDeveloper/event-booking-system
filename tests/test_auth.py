import pytest
from sqlalchemy import select
from app.models.user import User, Role
from app.auth.utils import hash_password


async def create_test_user(db_session):
    user = User(
        username="reza",
        email="reza@gmail.com",
        hashed_password=hash_password("testpass"),
        role=Role.ADMIN,
        is_active=True,
    )

    db_session.add(user)
    await db_session.commit()
    await db_session.refresh(user)
    return user


async def get_user(db_session):

    query = select(User).where(User.role == Role.USER)
    result = await db_session.execute(query)
    return result.scalar_one_or_none()

    # async def test_login_success(client, db_session):
    #     await create_test_user(db_session)
    #
    #     response = await client.post(
    #         "/api/v1/auth/login",
    #         data={"username": "fardad@gmail.com", "password": "testpass"},
    #     )
    #
    #     assert response.status_code == 200
    #     data = response.json()
    #     assert "access_token" in data
    #     assert "refresh_token" in data
    #     assert data["token_type"] == "bearer"

    # async def test_login_email_failed(client, db_session):
    #
    #     await create_test_user(db_session)
    #
    #     response = await client.post("api/v1/auth/login", data={"username": "reza@gmail.com", "password": "testpass"})
    #
    #     assert response.status_code == 404
    #     assert response.json()['detail'] == 'email not found'

    #
    # async def test_login_password_failed(client, db_session):
    #
    #     await create_test_user(db_session)
    #

    # response = await client.post(
    #     "api/v1/auth/login",
    #     data={"username": "fardad@gmail.com", "password": "testpassfailed"},
    # )


#
#     assert response.status_code == 401
#     assert response.json()['detail'] == 'Incorrect email or password'


# RBAC tests

async def get_token(client, email, password):

    response = await client.post('api/v1/auth/login', data={"username": email, "password": password})

    assert response.status_code == 200
    assert response.json()['access_token']


async def test_admin_access_success(client, db_session):

    admin = await create_test_user(db_session)
    token = await get_token(client, "reza@gmail.com", "testpass")

    response = await client.get(f"users/admin?user_id={admin.id}", headers={"Authorization": f"Bearer {token}"})

    assert response.status_code == 200
