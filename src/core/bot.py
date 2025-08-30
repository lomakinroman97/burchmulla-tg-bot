"""
Основной класс бота.
"""
import asyncio
import signal
import sys
from typing import Optional
from loguru import logger
from src.config.settings import settings
from src.services.booking_service import BookingService
from src.services.notification_service import NotificationService


class BookingBot:
    """Основной класс бота для работы с бронированиями."""
    
    def __init__(self):
        """Инициализация бота."""
        self.booking_service = BookingService()
        self.notification_service = NotificationService()
        self.is_running = False
        self.check_task: Optional[asyncio.Task] = None
        
        # Настройка обработчиков сигналов
        signal.signal(signal.SIGINT, self._signal_handler)
        signal.signal(signal.SIGTERM, self._signal_handler)
        
        logger.info("Booking bot initialized")
    
    async def start(self) -> None:
        """Запуск бота."""
        try:
            logger.info("Starting booking bot...")
            
            # Тестирование соединений
            await self._test_connections()
            
            # Отправка тестового сообщения
            await self._send_startup_message()
            
            # Запуск основного цикла
            self.is_running = True
            await self._run_main_loop()
            
        except Exception as e:
            logger.error(f"Error starting bot: {str(e)}")
            raise
    
    async def stop(self) -> None:
        """Остановка бота."""
        logger.info("Stopping booking bot...")
        self.is_running = False
        
        if self.check_task:
            self.check_task.cancel()
            try:
                await self.check_task
            except asyncio.CancelledError:
                pass
        
        logger.info("Booking bot stopped")
    
    async def _test_connections(self) -> None:
        """Тестирование всех соединений."""
        logger.info("Testing connections...")
        
        # Тест Telegram
        telegram_ok = await self.notification_service.test_connection()
        if not telegram_ok:
            raise Exception("Telegram connection test failed")
        
        # Тест источника данных
        data_ok = await self.booking_service.test_connection()
        if not data_ok:
            logger.warning("Data source connection test failed")
        
        logger.info("All connection tests completed")
    
    async def _send_startup_message(self) -> None:
        """Отправка сообщения о запуске бота."""
        try:
            startup_text = (
                "🤖 **Бот запущен**\n\n"
                f"📊 **Режим:** {settings.environment.title()}\n"
                f"⏰ **Интервал проверки:** {settings.check_interval} сек\n"
                f"📝 **Уровень логирования:** {settings.log_level}\n\n"
                "Бот готов к работе! 🚀"
            )
            
            await self.notification_service.send_test_message(startup_text)
            
        except Exception as e:
            logger.error(f"Failed to send startup message: {str(e)}")
    
    async def _run_main_loop(self) -> None:
        """Основной цикл работы бота."""
        logger.info(f"Starting main loop with {settings.check_interval}s interval")
        
        while self.is_running:
            try:
                # Проверка новых бронирований
                await self._check_new_bookings()
                
                # Ожидание до следующей проверки
                await asyncio.sleep(settings.check_interval)
                
            except asyncio.CancelledError:
                logger.info("Main loop cancelled")
                break
            except Exception as e:
                logger.error(f"Error in main loop: {str(e)}")
                await asyncio.sleep(10)  # Пауза перед повторной попыткой
    
    async def _check_new_bookings(self) -> None:
        """Проверка новых бронирований."""
        try:
            logger.info("Checking for new bookings...")
            
            # Получение новых бронирований
            new_bookings = await self.booking_service.get_new_bookings()
            
            if new_bookings:
                logger.info(f"Found {len(new_bookings)} new bookings")
                
                # Отправка уведомлений
                messages = await self.notification_service.send_booking_notifications(new_bookings)
                
                logger.info(f"Sent {len(messages)} notifications")
            else:
                logger.debug("No new bookings found")
                
        except Exception as e:
            logger.error(f"Error checking new bookings: {str(e)}")
    
    def _signal_handler(self, signum, frame) -> None:
        """Обработчик сигналов для graceful shutdown."""
        logger.info(f"Received signal {signum}, shutting down...")
        asyncio.create_task(self.stop())
        sys.exit(0)
