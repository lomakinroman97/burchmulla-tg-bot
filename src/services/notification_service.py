"""
Сервис для отправки уведомлений.
"""
from typing import List, Optional
from loguru import logger
from src.models.booking import Booking
from src.models.message import Message
from src.clients.telegram_client import TelegramClient


class NotificationService:
    """Сервис для отправки уведомлений о бронированиях."""
    
    def __init__(self):
        """Инициализация сервиса."""
        self.telegram_client = TelegramClient()
        logger.info("Notification service initialized")
    
    async def send_booking_notifications(self, bookings: List[Booking]) -> List[Message]:
        """
        Отправка уведомлений о бронированиях.
        
        Args:
            bookings: Список бронирований для уведомления
            
        Returns:
            Список отправленных сообщений
        """
        if not bookings:
            logger.info("No bookings to notify about")
            return []
        
        messages = []
        for booking in bookings:
            message = await self._send_booking_notification(booking)
            if message:
                messages.append(message)
        
        logger.info(f"Sent {len(messages)} booking notifications")
        return messages
    
    async def _send_booking_notification(self, booking: Booking) -> Optional[Message]:
        """
        Отправка уведомления о конкретном бронировании.
        
        Args:
            booking: Бронирование для уведомления
            
        Returns:
            Объект сообщения или None в случае ошибки
        """
        try:
            # Форматируем текст сообщения
            message_text = booking.to_message_text()
            
            # Отправляем сообщение
            message = await self.telegram_client.send_booking_message(message_text)
            
            if message and message.is_sent:
                logger.info(f"Booking notification sent successfully for booking {booking.id}")
            else:
                logger.error(f"Failed to send booking notification for booking {booking.id}")
            
            return message
            
        except Exception as e:
            logger.error(f"Error sending booking notification for booking {booking.id}: {str(e)}")
            return None
    
    async def send_test_message(self, text: str = "Тестовое сообщение от бота") -> Optional[Message]:
        """
        Отправка тестового сообщения.
        
        Args:
            text: Текст тестового сообщения
            
        Returns:
            Объект сообщения или None в случае ошибки
        """
        try:
            logger.info("Sending test message")
            message = await self.telegram_client.send_message(text)
            
            if message and message.is_sent:
                logger.info("Test message sent successfully")
            else:
                logger.error("Failed to send test message")
            
            return message
            
        except Exception as e:
            logger.error(f"Error sending test message: {str(e)}")
            return None
    
    async def test_connection(self) -> bool:
        """
        Тестирование соединения с Telegram.
        
        Returns:
            True если соединение успешно, False в противном случае
        """
        return await self.telegram_client.test_connection()
