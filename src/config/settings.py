"""
Конфигурация приложения.
"""
from typing import Optional
from pydantic_settings import BaseSettings
from pydantic import validator
import os


class Settings(BaseSettings):
    """Настройки приложения."""
    
    # Telegram Configuration
    telegram_bot_token: str
    telegram_channel_id: str
    
    # Environment Configuration
    environment: str = "development"
    log_level: str = "INFO"
    
    # Booking Check Configuration
    check_interval: int = 300  # seconds
    
    # API Configuration (for future use)
    api_base_url: Optional[str] = None
    api_token: Optional[str] = None
    api_timeout: int = 30
    
    # Logging Configuration
    log_file_path: str = "logs/bot.log"
    log_max_size: str = "10MB"
    log_backup_count: int = 5
    
    @validator("environment")
    def validate_environment(cls, v: str) -> str:
        """Валидация окружения."""
        allowed_environments = ["development", "staging", "production"]
        if v not in allowed_environments:
            raise ValueError(f"Environment must be one of {allowed_environments}")
        return v
    
    @validator("log_level")
    def validate_log_level(cls, v: str) -> str:
        """Валидация уровня логирования."""
        allowed_levels = ["DEBUG", "INFO", "WARNING", "ERROR", "CRITICAL"]
        if v.upper() not in allowed_levels:
            raise ValueError(f"Log level must be one of {allowed_levels}")
        return v.upper()
    
    @validator("telegram_channel_id")
    def validate_channel_id(cls, v: str) -> str:
        """Валидация ID канала."""
        if not v.startswith("-100"):
            raise ValueError("Channel ID must start with -100")
        return v
    
    class Config:
        env_file = ".env"
        env_file_encoding = "utf-8"
        case_sensitive = False


# Глобальный экземпляр настроек
settings = Settings()
