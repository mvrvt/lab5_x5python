"""Доменные тесты book_room. Допишите тесты по TODO ниже."""

from datetime import datetime

import pytest

from app.service import book_room
from app.models import Booking

# TODO: пометьте каждый тест в этом файле маркером unit (@pytest.mark.unit)

def at(hour: int, minute: int = 0) -> datetime:
    return datetime(2027, 3, 16, hour, minute)

# TODO: тест успешного бронирования без пересечений:
#  бронирование появляется в fake_bookings.added
@pytest.mark.unit
def test_books_free_room(room, fake_rooms, fake_bookings):
    booking = book_room(
        room.id, "Анна", at(10), at(11), fake_rooms, fake_bookings
    )

    assert fake_bookings.added == [booking]


# TODO: тест на несуществующую комнату: поднимается LookupError
@pytest.mark.unit
def test_rejects_unknown_room(room, fake_rooms, fake_bookings):
    before = fake_bookings.added.copy()

    with pytest.raises(LookupError):
        book_room(room.id + 1, "Анна", at(10), at(11), fake_rooms, fake_bookings)

    assert fake_bookings.added == before


# TODO: тест на интервал, где начало не раньше конца (start >= end):
#  поднимается ValueError
@pytest.mark.unit
@pytest.mark.parametrize("end", [at(10), at(9)], ids=["equal", "reserved"])
def test_rejects_invalid_interval(end, room, fake_rooms, fake_bookings):
    before = fake_bookings.added.copy()

    with pytest.raises(ValueError):
        book_room(room.id, "Анна", at(10), end, fake_rooms, fake_bookings)

    assert fake_bookings.added == before


# TODO: параметризованный тест границ пересечения. Заранее добавьте
#  в fake_bookings.added бронирование на 10:00-11:00 и параметризуйте
#  интервалы:
#  - (09:00, 10:00) не пересекается, бронирование должно пройти
#  - (11:00, 12:00) не пересекается, бронирование должно пройти
#  - (10:30, 11:30) пересекается частично, ValueError
#  - (09:30, 10:30) пересекается частично, ValueError
#  - (10:00, 11:00) совпадает полностью, ValueError
#  - (09:00, 12:00) полностью покрывает существующее бронирование, ValueError
#  - (10:15, 10:45) полностью внутри существующего бронирования, ValueError
@pytest.mark.unit
@pytest.mark.parametrize(
    "start, end, overlaps",
    [
        pytest.param(at(9), at(10), False, id="touches-start"),
        pytest.param(at(11), at(12), False, id="touches-end"),
        pytest.param(at(9, 30), at(10, 30), True, id="overlaps-start"),
        pytest.param(at(10, 30), at(11, 30), True, id="overlaps-end"),
        pytest.param(at(10), at(11), True, id="same-interval"),
        pytest.param(at(9), at(12), True, id="contains-booking"),
        pytest.param(at(10, 15), at(10, 45), True, id="inside-booking"),
    ],
)


# TODO: в негативных случаях проверьте, что fake_bookings.added
#  не изменился по сравнению с состоянием до вызова
def test_booking_boundaries(start, end, overlaps, room, fake_rooms, fake_bookings):
    fake_bookings.add(
        Booking(room_id=room.id, organizer="Анна", start_time = at(10), end_time = at(11))
    )
    before = fake_bookings.added.copy()

    if overlaps:
        with pytest.raises(ValueError):
            book_room(room.id, "Борис", start, end, fake_rooms, fake_bookings)
        assert fake_bookings.added == before
    else:
        booking = book_room(room.id, "Борис", start, end, fake_rooms, fake_bookings)
        assert fake_bookings.added == before + [booking]
