"""
Сервис для работы с бронированиями.
"""
from datetime import datetime
from typing import List, Optional
from loguru import logger
from src.config.settings import settings
from src.models.booking import Booking
from src.clients.booking_api_client import BookingAPIClient
from src.utils.mock_data import generate_mock_booking


class BookingService:
    """Сервис для работы с бронированиями."""
    
    def __init__(self):
        """Инициализация сервиса."""
        self.api_client = BookingAPIClient()
        self.last_check_time = datetime.now()
        logger.info("Booking service initialized")
    
    async def get_new_bookings(self) -> List[Booking]:
        """
        Получение новых бронирований.
        
        Returns:
            Список новых бронирований
        """
        if settings.environment == "development":
            # В тестовом режиме генерируем mock-данные
            return await self._get_mock_bookings()
        else:
            # В production режиме получаем данные из API
            return await self._get_api_bookings()
    
    async def _get_mock_bookings(self) -> List[Booking]:
        """Получение mock-бронирований для тестового режима."""
        # Генерируем случайное количество бронирований (0-3)
        import random
        count = random.randint(0, 3)
        
        if count == 0:
            logger.info("No new mock bookings generated")
            return []
        
        bookings = [generate_mock_booking() for _ in range(count)]
        logger.info(f"Generated {len(bookings)} mock bookings")
        return bookings
    
    async def _get_api_bookings(self) -> List[Booking]:
        """Получение бронирований из API."""
        try:
            since = self.last_check_time.isoformat()
            bookings = await self.api_client.get_new_bookings(since)
            self.last_check_time = datetime.now()
            return bookings
        except Exception as e:
            logger.error(f"Failed to get API bookings: {str(e)}")
            return []
    
    async def get_all_bookings(self, limit: int = 10) -> List[Booking]:
        """
        Получение всех бронирований.
        
        Args:
            limit: Максимальное количество бронирований
            
        Returns:
            Список бронирований
        """
        if settings.environment == "development":
            return [generate_mock_booking() for _ in range(min(limit, 5))]
        else:
            return await self.api_client.get_bookings(limit)
    
    async def test_connection(self) -> bool:
        """
        Тестирование соединения с источником данных.
        
        Returns:
            True если соединение успешно, False в противном случае
        """
        if settings.environment == "development":
            logger.info("Development mode: connection test always successful")
            return True
        else:
            return await self.api_client.test_connection()
