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
        "/api/v1/auth/login",  # ← دقت کن اسلش اولش باشه
        data={"username": email, "password": password},
    )
    assert response.status_code == 200, f"Login failed: {response.json()}"
    return response.json()["access_token"]


async def test_admin_access_success(client, db_session):
    await create_test_user(db_session)
    token = await get_token(client, "reza@gmail.com", "testpass")

    response = await client.get(
        "/users/admin",
        headers={"Authorization": f"Bearer {token}"},
    )

    assert response.status_code == 200

# test Refresh Reuse Detection


# async def login_and_get_tokens(client, email, password):
#     response = await client.post(
#         "/api/v1/auth/login",
#         data={"username": email, "password": password},
#     )
#     assert response.status_code == 200, f"Login failed: {response.json()}"
#     data = response.json()
#     return data["access_token"]
#
#
# async def test_refresh_token_success(client, db_session):
#
#     admin = await create_test_user(db_session)
#     access_token = await login_and_get_tokens(client, "reza@gmail.com", "testpass")
#
#     response = await client.get(f"users/admin?user_id={admin.id}", headers={"Authorization": f"Bearer {access_token}"})
#
#     assert response.status_code == 403
    # return response.json()['access_token']
