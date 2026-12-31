from datetime import timezone, datetime
from uuid import uuid4

from app.models.event import Event
from app.schema.event import EventStatus
from tests.test_auth import create_test_user
from tests.test_tokens import get_token


# async def test_create_event_success(client, db_session):
#     await create_test_user(db_session)  # یا create_test_admin
#     token = await get_token(client, "reza@gmail.com", "testpass")
#
#     response = await client.post(
#         "/events/",
#         headers={"Authorization": f"Bearer {token}"},
#         json={
#             "title": "Test Event",
#             "price": 100000,
#             "capacity": 50,
#             "place": "Tehran",
#             "start_at": "2026-12-30T10:00:00Z",
#             "end_at": "2026-12-30T12:00:00Z",
#         },
#     )
#
#     assert response.status_code == 201
#     data = response.json()
#     assert data["title"] == "Test Event"
#     assert data["price"] == 100000
#     assert data["capacity"] == 50


# async def test_create_event_failed_date(client, db_session):
#     await create_test_user(db_session)
#     token = await get_token(client, "reza@gmail.com", "testpass")
#
#     response = await client.post(
#         "/events/",
#         headers={"Authorization": f"Bearer {token}"},
#         json={
#             "title": "Test Event",
#             "price": 100000,
#             "capacity": 50,
#             "place": "Tehran",
#             "start_at": "2026-12-30T10:00:00Z",
#             "end_at": "2026-12-30T08:00:00Z",
#         },
#     )
#
#     assert response.status_code == 422
#     data = response.json()
#     assert data["title"] == "Test Event"
#     assert data["price"] == 100000
#     assert data["detail"] == "End date must be after start date"


# async def test_create_event_forbidden_for_non_admin(client, db_session):
#     await create_test_user(db_session)
#     token = await get_token(client, "reza@gmail.com", "testpass")
#
#     response = await client.post(
#         "/events/",
#         headers={"Authorization": f"Bearer {token}"},
#         json={
#             "title": "Test Event",
#             "price": 100000,
#             "capacity": 50,
#             "place": "Tehran",
#             "start_at": "2026-12-30T10:00:00Z",
#             "end_at": "2026-12-30T12:00:00Z",
#         },
#     )
#
#     assert response.status_code == 403
#     assert response.json()["detail"] == "Admin access required"


# async def test_delete_event_forbidden_for_non_admin(client, db_session):
#     await create_test_user(db_session)
#     token = await get_token(client, "reza@gmail.com", "testpass")
#
#     response = await client.post(
#         "/events/event_id",
#         headers={"Authorization": f"Bearer {token}"},
#         json={
#             "title": "Test Event",
#             "price": 100000,
#             "capacity": 50,
#             "place": "Tehran",
#             "start_at": "2026-12-30T10:00:00Z",
#             "end_at": "2026-12-30T12:00:00Z",
#         },
#     )
#
#     assert response.status_code == 403
#     assert response.json()["detail"] == "Admin access required"

# async def test_update_event_forbidden_for_non_admin(client, db_session):
#     await create_test_user(db_session)
#     token = await get_token(client, "reza@gmail.com", "testpass")
#
#     response = await client.post(
#                 "/events/",
#                 headers={"Authorization": f"Bearer {token}"},
#                 json={
#                     "title": "Test Event",
#                     "price": 100000,
#                     "capacity": 50,
#                     "place": "Tehran",
#                     "start_at": "2026-12-30T10:00:00Z",
#                     "end_at": "2026-12-30T12:00:00Z",
#                 },
#             )
#     assert response.json()["detail"] == "Admin access required"
#
#     event_id = response.json()['id']
#
#     response2 = await client.patch(
#         f"/events/{event_id}",
#         headers={"Authorization": f"Bearer {token}"},
#         json={"title": "TestEvent2"}
#     )
#
#     assert response2.status_code == 200
#     assert response2.json()["detail"] == "Admin access required"

# test get_events(3 principle)
# async def test_get_event_success(client, db_session):
#     event = Event(
#         title="Test Event",
#         price=100000,
#         capacity=50,
#         place="Tehran",
#         start_at=datetime(2026, 12, 30, 10, 0, tzinfo=timezone.utc),
#         end_at=datetime(2026, 12, 30, 12, 0, tzinfo=timezone.utc),
#         status=EventStatus.PUBLISHED,
#     )
#
#     db_session.add(event)
#     await db_session.commit()
#     await db_session.refresh(event)
#
#     response = await client.get(f"/events/{event.id}")
#     assert response.status_code == 200
#     data = response.json()
#     assert data["id"] == str(event.id)
#     assert data["title"] == "Test Event"
#     assert data["price"] == 100000

# async def test_get_event_not_found(client):
#     response = await client.get(f"/events/{uuid4()}")  # آیدی تصادفی
#     assert response.status_code == 404
#     assert response.json()['detail'] == "Event not found"

# async def test_create_event_success(client, db_session):
#     await create_test_user(db_session)
#     token = await get_token(client, "reza@gmail.com", "testpass")
#
#     response = await client.post(
#         "/events/",
#         headers={"Authorization": f"Bearer {token}"},
#         json={
#             "title": "Test Event",
#             "price": 100000,
#             "capacity": 50,
#             "place": "Tehran",
#             "start_at": "2026-12-30T10:00:00Z",
#             "end_at": "2026-12-30T12:00:00Z",
#         },
#     )
#
#     assert response.status_code == 201
#     data = response.json()
#     assert data["title"] == "Test Event"
#     assert data["price"] == 100000
#     assert data["capacity"] == 50

# async def test_create_event_forbidden_non_admin(client, db_session):
#
#     await create_test_user(db_session)  # Role.USER
#     token = await get_token(client, "reza@gmail.com", "testpass")
#
#     response = await client.post(
#         "/events/",
#         headers={"Authorization": f"Bearer {token}"},
#         json={
#             "title": "Test Event",
#             "price": 100000,
#             "capacity": 50,
#             "place": "Tehran",
#             "start_at": "2026-12-30T10:00:00Z",
#             "end_at": "2026-12-30T12:00:00Z",
#         },
#     )
#
#     assert response.status_code == 403
#     assert response.json()["detail"] == "Admin access required"


# async def test_update_event_success(client, db_session):
#     event = Event(
#         title="Old Title",
#         price=100000,
#         capacity=50,
#         place="Tehran",
#         start_at=datetime(2026, 12, 30, 10, 0, tzinfo=timezone.utc),
#         end_at=datetime(2026, 12, 30, 12, 0, tzinfo=timezone.utc),
#         status=EventStatus.DRAFT,
#     )
#     db_session.add(event)
#     await db_session.commit()
#     await db_session.refresh(event)
#
#     await create_test_user(db_session)
#     token = await get_token(client, "reza@gmail.com", "testpass")
#
#     response = await client.patch(
#         f"/events/{event.id}",
#         headers={"Authorization": f"Bearer {token}"},
#         json={"title": "New Title", "price": 200000},
#     )
#
#     assert response.status_code == 200
#     data = response.json()
#     assert data["title"] == "New Title"
#     assert data["price"] == 200000


# async def test_update_event_forbidden_non_admin(client, db_session):
#     event = Event(
#         title="Old Title",
#         price=100000,
#         capacity=50,
#         place="Tehran",
#         start_at=datetime(2026, 12, 30, 10, 0, tzinfo=timezone.utc),
#         end_at=datetime(2026, 12, 30, 12, 0, tzinfo=timezone.utc),
#         status=EventStatus.DRAFT,
#     )
#     db_session.add(event)
#     await db_session.commit()
#     await db_session.refresh(event)
#
#     await create_test_user(db_session)
#     token = await get_token(client, "reza@gmail.com", "testpass")
#
#     response = await client.patch(
#         f"/events/{event.id}",
#         headers={"Authorization": f"Bearer {token}"},
#         json={"title": "New Title"},
#     )
#
#     assert response.status_code == 403
#     assert response.json()["detail"] == "Admin access required"

#
# async def test_delete_event_success(client, db_session):
#     event = Event(
#         title="Test Event",
#         price=100000,
#         capacity=50,
#         place="Tehran",
#         start_at=datetime(2026, 12, 30, 10, 0, tzinfo=timezone.utc),
#         end_at=datetime(2026, 12, 30, 12, 0, tzinfo=timezone.utc),
#         status=EventStatus.DRAFT,
#     )
#     db_session.add(event)
#     await db_session.commit()
#     await db_session.refresh(event)
#
#     await create_test_user(db_session)
#     token = await get_token(client, "reza@gmail.com", "testpass")
#
#     response = await client.delete(
#         f"/events/{event.id}",
#         headers={"Authorization": f"Bearer {token}"},
#     )
#
#     assert response.status_code == 204

# async def test_delete_event_forbidden_non_admin(client, db_session):
#     event = Event(
#         title="Test Event",
#         price=100000,
#         capacity=50,
#         place="Tehran",
#         start_at=datetime(2026, 12, 30, 10, 0, tzinfo=timezone.utc),
#         end_at=datetime(2026, 12, 30, 12, 0, tzinfo=timezone.utc),
#         status=EventStatus.DRAFT,
#     )
#     db_session.add(event)
#     await db_session.commit()
#     await db_session.refresh(event)
#
#     await create_test_user(db_session)
#     token = await get_token(client, "reza@gmail.com", "testpass")
#
#     response = await client.delete(
#         f"/events/{event.id}",
#         headers={"Authorization": f"Bearer {token}"},
#     )
#
#     assert response.status_code == 403
#     assert response.json()["detail"] == "Admin access required"