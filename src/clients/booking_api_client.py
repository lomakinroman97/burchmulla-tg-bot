"""
Клиент для работы с API бронирований.
"""
from typing import List, Optional
import aiohttp
from loguru import logger
from src.config.settings import settings
from src.models.booking import Booking


class BookingAPIClient:
    """Клиент для работы с API бронирований."""
    
    def __init__(self):
        """Инициализация клиента."""
        self.base_url = settings.api_base_url
        self.token = settings.api_token
        self.timeout = settings.api_timeout
        
        if not self.base_url:
            logger.warning("API base URL not configured")
        
        logger.info(f"Booking API client initialized. Base URL: {self.base_url}")
    
    async def get_bookings(self, limit: int = 10) -> List[Booking]:
        """
        Получение списка бронирований.
        
        Args:
            limit: Максимальное количество бронирований
            
        Returns:
            Список бронирований
        """
        if not self.base_url:
            logger.warning("Cannot fetch bookings: API base URL not configured")
            return []
        
        try:
            headers = {}
            if self.token:
                headers["Authorization"] = f"Bearer {self.token}"
            
            async with aiohttp.ClientSession(timeout=aiohttp.ClientTimeout(total=self.timeout)) as session:
                async with session.get(
                    f"{self.base_url}/bookings",
                    headers=headers,
                    params={"limit": limit}
                ) as response:
                    if response.status == 200:
                        data = await response.json()
                        bookings = [Booking(**booking_data) for booking_data in data]
                        logger.info(f"Fetched {len(bookings)} bookings from API")
                        return bookings
                    else:
                        logger.error(f"API request failed with status {response.status}")
                        return []
                        
        except Exception as e:
            logger.error(f"Failed to fetch bookings: {str(e)}")
            return []
    
    async def get_new_bookings(self, since: str) -> List[Booking]:
        """
        Получение новых бронирований с определенной даты.
        
        Args:
            since: Дата в формате ISO
            
        Returns:
            Список новых бронирований
        """
        if not self.base_url:
            logger.warning("Cannot fetch new bookings: API base URL not configured")
            return []
        
        try:
            headers = {}
            if self.token:
                headers["Authorization"] = f"Bearer {self.token}"
            
            async with aiohttp.ClientSession(timeout=aiohttp.ClientTimeout(total=self.timeout)) as session:
                async with session.get(
                    f"{self.base_url}/bookings/new",
                    headers=headers,
                    params={"since": since}
                ) as response:
                    if response.status == 200:
                        data = await response.json()
                        bookings = [Booking(**booking_data) for booking_data in data]
                        logger.info(f"Fetched {len(bookings)} new bookings from API")
                        return bookings
                    else:
                        logger.error(f"API request failed with status {response.status}")
                        return []
                        
        except Exception as e:
            logger.error(f"Failed to fetch new bookings: {str(e)}")
            return []
    
    async def test_connection(self) -> bool:
        """
        Тестирование соединения с API.
        
        Returns:
            True если соединение успешно, False в противном случае
        """
        if not self.base_url:
            logger.warning("Cannot test connection: API base URL not configured")
            return False
        
        try:
            headers = {}
            if self.token:
                headers["Authorization"] = f"Bearer {self.token}"
            
            async with aiohttp.ClientSession(timeout=aiohttp.ClientTimeout(total=self.timeout)) as session:
                async with session.get(f"{self.base_url}/health", headers=headers) as response:
                    if response.status == 200:
                        logger.info("API connection test successful")
                        return True
                    else:
                        logger.error(f"API health check failed with status {response.status}")
                        return False
                        
        except Exception as e:
            logger.error(f"API connection test failed: {str(e)}")
            return False
