from datetime import timedelta

from app.auth.jwt_handler import create_access_token, decode_token_test
from app.auth.utils import hash_password
from app.models.user import User, Role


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


async def get_token(client, email, password):
    response = await client.post(
        "/api/v1/auth/login",
        data={"username": email, "password": password},
    )
    assert response.status_code == 200, f"Login failed: {response.json()}"
    return response.json()["access_token"]


# async def test_admin_access_success(client, db_session):
#     await create_test_user(db_session)
#     token = await get_token(client, "reza@gmail.com", "testpass")
#
#     response = await client.get(
#         "/users/admin",
#         headers={"Authorization": f"Bearer {token}"},
#     )
#
#     assert response.status_code == 200

# test Refresh Reuse Detection

# /tokens/refresh_token
# async def test_refresh_token_success(client, db_session):
#     await create_test_user(db_session)
#     token = await get_token(client, "reza@gmail.com", "testpass")
#
#     response1 = await client.post('/tokens/refresh_token', json={"refresh_token": token})
#     assert response1.status_code == 201
#     new_refresh = response1.json()['refresh_token']
#
#     response2 = await client.post('/tokens/refresh_token', json={"refresh_token": new_refresh})
#     assert response2.status_code == 201
#
#     response3 = await client.post('/tokens/refresh_token', json={"refresh_token": new_refresh})
#     assert response3.status_code == 403
#     assert response3.json()['detail'] == "Refresh token reuse detected"

# logout test


# async def test_logout_success(client, db_session):
#     await create_test_user(db_session)
#     token = await get_token(client, "reza@gmail.com", "testpass")
#
#     response1 = await client.post('/api/v1/auth/logout', json={"refresh_token": token})
#
#     assert response1.status_code == 200
#
#     response2 = await client.post("/tokens/refresh_token", json={"refresh_token": token})
#
#     assert response2.status_code == 403
#     assert response2.json()['detail'] == "Refresh token revoked"


# expire token test
async def test_expire_token_success(client, db_session):
    await create_test_user(db_session)

    expired_token = create_access_token(
        subject="reza@gmail.com",
        roles=Role.ADMIN,
        expires_delta=timedelta(seconds=-1),
    )

    response = await client.get(
        "users/admin", headers={"Authorization": f"Bearer {expired_token}"}
    )

    assert response.status_code == 401
    assert response.json()["detail"] == "Token expired"
