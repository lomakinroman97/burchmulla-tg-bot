"""
Настройка логирования.
"""
import os
import sys
from pathlib import Path
from loguru import logger
from src.config.settings import settings


def setup_logger() -> None:
    """Настройка логирования с ротацией."""
    
    # Удаляем стандартный обработчик
    logger.remove()
    
    # Создаем папку для логов
    log_dir = Path(settings.log_file_path).parent
    log_dir.mkdir(parents=True, exist_ok=True)
    
    # Настройка логирования в консоль
    logger.add(
        sys.stdout,
        format="<green>{time:YYYY-MM-DD HH:mm:ss}</green> | <level>{level: <8}</level> | <cyan>{name}</cyan>:<cyan>{function}</cyan>:<cyan>{line}</cyan> - <level>{message}</level>",
        level=settings.log_level,
        colorize=True
    )
    
    # Настройка логирования в файл с ротацией
    logger.add(
        settings.log_file_path,
        format="{time:YYYY-MM-DD HH:mm:ss} | {level: <8} | {name}:{function}:{line} - {message}",
        level=settings.log_level,
        rotation=settings.log_max_size,
        retention=settings.log_backup_count,
        compression="zip"
    )
    
    logger.info(f"Logger initialized with level: {settings.log_level}")
    logger.info(f"Log file: {settings.log_file_path}")
