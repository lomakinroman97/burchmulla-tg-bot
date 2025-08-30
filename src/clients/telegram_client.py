"""
Клиент для работы с Telegram API.
"""
from typing import Optional
from telegram import Bot
from telegram.error import TelegramError
from loguru import logger
from src.config.settings import settings
from src.models.message import Message


class TelegramClient:
    """Клиент для отправки сообщений в Telegram."""
    
    def __init__(self):
        """Инициализация клиента."""
        self.bot = Bot(token=settings.telegram_bot_token)
        self.channel_id = settings.telegram_channel_id
        logger.info(f"Telegram client initialized for channel: {self.channel_id}")
    
    async def send_message(self, text: str, parse_mode: str = "Markdown") -> Optional[Message]:
        """
        Отправка сообщения в канал.
        
        Args:
            text: Текст сообщения
            parse_mode: Режим парсинга (Markdown, HTML)
            
        Returns:
            Объект сообщения или None в случае ошибки
        """
        try:
            logger.info(f"Sending message to channel {self.channel_id}")
            logger.debug(f"Message text: {text[:100]}...")
            
            result = await self.bot.send_message(
                chat_id=self.channel_id,
                text=text,
                parse_mode=parse_mode
            )
            
            message = Message(
                id=str(result.message_id),
                text=text,
                chat_id=self.channel_id,
                sent_at=result.date,
                is_sent=True
            )
            
            logger.info(f"Message sent successfully. Message ID: {result.message_id}")
            return message
            
        except TelegramError as e:
            error_msg = f"Failed to send message: {str(e)}"
            logger.error(error_msg)
            
            message = Message(
                text=text,
                chat_id=self.channel_id,
                is_sent=False,
                error_message=error_msg
            )
            return message
    
    async def send_booking_message(self, booking_text: str) -> Optional[Message]:
        """
        Отправка сообщения о бронировании.
        
        Args:
            booking_text: Текст сообщения о бронировании
            
        Returns:
            Объект сообщения или None в случае ошибки
        """
        return await self.send_message(booking_text, parse_mode="Markdown")
    
    async def test_connection(self) -> bool:
        """
        Тестирование соединения с Telegram API.
        
        Returns:
            True если соединение успешно, False в противном случае
        """
        try:
            me = await self.bot.get_me()
            logger.info(f"Bot connection test successful. Bot: @{me.username}")
            return True
        except TelegramError as e:
            logger.error(f"Bot connection test failed: {str(e)}")
            return False
