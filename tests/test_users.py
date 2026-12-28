from app.auth.utils import hash_password
from app.models.user import User, Role


async def create_test_user(db_session):
    user = User(
        username="reza",
        email="reza@gmail.com",
        hashed_password=hash_password("testpass"),
        role=Role.USER,
        is_active=True,
    )

    db_session.add(user)
    await db_session.commit()
    await db_session.refresh(user)
    return user


async def get_token(client, email, password):
    response = await client.post(
        "api/v1/auth/login", data={"username": email, "password": password}
    )

    return response.json()["access_token"]
    # response2 = await client.get("/api/v1/auth/users", headers={"Authorization": f"Bearer {token}"})

    # is_active = response2.json()['is_active']

    # assert response2.status_code == 200
    # return response


# async def test_inactive_user(db_session, client):
#
#     await create_test_user(db_session)
#
#     token = await get_token(client, "reza@gmail.com", "testpass")
#
#     response = await client.get("api/v1/auth/users",  headers={"Authorization": f"Bearer {token}"})
#
#     data = response.json()
#
#     assert response.status_code == 400
#
#     assert data['detail'] == 'Inactive user'


# async def test_active_user(db_session, client):
#
#     await create_test_user(db_session)
#
#     token = await get_token(client, "reza@gmail.com", "testpass")
#
#     response = await client.get(
#         "api/v1/auth/users", headers={"Authorization": f"Bearer {token}"}
#     )
#
#     assert response.status_code == 200

# async def test_admin_access_failed(db_session, client):
#
#     await create_test_user(db_session)
#     token = await get_token(client, "reza@gmail.com", "testpass")
#
#     response = await client.get("users/admin", headers={"Authorization": f'Bearer {token}'})
#
#     assert response.status_code == 403
#     assert response.json()['detail'] == "Admin access required"
