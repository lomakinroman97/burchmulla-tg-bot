"""
Точка входа в приложение.
"""
import asyncio
import sys
from loguru import logger
from src.config.settings import settings
from src.utils.logger import setup_logger
from src.core.bot import BookingBot


async def main() -> None:
    """Основная функция приложения."""
    try:
        # Настройка логирования
        setup_logger()
        
        logger.info("=" * 50)
        logger.info("Starting Telegram Booking Bot")
        logger.info(f"Environment: {settings.environment}")
        logger.info(f"Channel ID: {settings.telegram_channel_id}")
        logger.info(f"Check interval: {settings.check_interval}s")
        logger.info("=" * 50)
        
        # Создание и запуск бота
        bot = BookingBot()
        await bot.start()
        
    except KeyboardInterrupt:
        logger.info("Application interrupted by user")
    except Exception as e:
        logger.error(f"Application error: {str(e)}")
        sys.exit(1)


if __name__ == "__main__":
    asyncio.run(main())
