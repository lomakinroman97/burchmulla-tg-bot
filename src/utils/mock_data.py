"""
Генератор mock-данных для тестового режима.
"""
import random
import uuid
from datetime import datetime, timedelta
from typing import List
from src.models.booking import Booking, BookingStatus


def generate_mock_booking() -> Booking:
    """Генерирует случайное бронирование для тестирования."""
    
    # Список имен для генерации
    names = [
        "Александр", "Мария", "Дмитрий", "Анна", "Сергей", "Елена", 
        "Андрей", "Ольга", "Владимир", "Татьяна", "Михаил", "Наталья",
        "Иван", "Екатерина", "Петр", "Ирина", "Николай", "Светлана"
    ]
    
    # Список фамилий
    surnames = [
        "Иванов", "Петров", "Сидоров", "Козлов", "Новиков", "Морозов",
        "Волков", "Соколов", "Лебедев", "Козлов", "Новиков", "Морозов"
    ]
    
    # Генерация случайных данных
    name = f"{random.choice(names)} {random.choice(surnames)}"
    phone = f"+7{random.randint(9000000000, 9999999999)}"
    
    # Дата бронирования (от сегодня до +30 дней)
    days_ahead = random.randint(1, 30)
    hours = random.randint(10, 22)  # Время с 10:00 до 22:00
    minutes = random.choice([0, 15, 30, 45])
    
    booking_date = datetime.now() + timedelta(days=days_ahead)
    booking_date = booking_date.replace(hour=hours, minute=minutes, second=0, microsecond=0)
    
    # Количество гостей
    guests_count = random.randint(1, 8)
    
    # Статус бронирования
    status = random.choice(list(BookingStatus))
    
    # Дополнительные заметки (50% вероятность)
    notes = None
    if random.random() < 0.5:
        notes_options = [
            "У окна, пожалуйста",
            "Детский стул",
            "Аллергия на орехи",
            "Вегетарианское меню",
            "Празднование дня рождения",
            "Романтический ужин"
        ]
        notes = random.choice(notes_options)
    
    return Booking(
        id=str(uuid.uuid4()),
        customer_name=name,
        customer_phone=phone,
        date=booking_date,
        guests_count=guests_count,
        status=status,
        notes=notes
    )


def generate_mock_bookings(count: int = 1) -> List[Booking]:
    """Генерирует список случайных бронирований."""
    return [generate_mock_booking() for _ in range(count)]
