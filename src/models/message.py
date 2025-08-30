"""
Модели данных для сообщений.
"""
from datetime import datetime
from typing import Optional
from pydantic import BaseModel, Field


class Message(BaseModel):
    """Модель сообщения."""
    
    id: Optional[str] = Field(default=None, description="ID сообщения в Telegram")
    text: str = Field(..., description="Текст сообщения")
    chat_id: str = Field(..., description="ID чата/канала")
    sent_at: Optional[datetime] = Field(default=None, description="Время отправки")
    is_sent: bool = Field(default=False, description="Статус отправки")
    error_message: Optional[str] = Field(default=None, description="Сообщение об ошибке")
    
    class Config:
        json_encoders = {
            datetime: lambda v: v.isoformat()
        }
