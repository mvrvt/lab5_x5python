from datetime import datetime

import pytest
from sqlalchemy import select

from app.models import Booking, Room
from app.repositories import BookingRepository, RoomRepository
from app.service import book_room


@pytest.mark.integration
def test_booking_is_written_to_postgres(db_session):
    room = Room(name="Тестовая переговорная", capacity=4)
    db_session.add(room)
    db_session.flush()

    start = datetime(2027, 3, 16, 10)
    end = datetime(2027, 3, 16, 11)
    rooms = RoomRepository(db_session)
    bookings = BookingRepository(db_session)
    booking = book_room(room.id, "Анна", start, end, rooms, bookings)

    query = select(Booking.room_id, Booking.start_time, Booking.end_time).where(
        Booking.id == booking.id
    )
    saved = db_session.execute(query).one()

    assert saved.room_id == room.id
    assert saved.start_time == start
    assert saved.end_time == end
    