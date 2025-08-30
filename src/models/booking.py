"""
Модели данных для бронирований.
"""
from datetime import datetime
from enum import Enum
from typing import Optional
from pydantic import BaseModel, Field


class BookingStatus(str, Enum):
    """Статусы бронирования."""
    PENDING = "pending"
    CONFIRMED = "confirmed"
    CANCELLED = "cancelled"
    COMPLETED = "completed"


class Booking(BaseModel):
    """Модель бронирования."""
    
    id: str = Field(..., description="Уникальный идентификатор бронирования")
    customer_name: str = Field(..., description="Имя клиента")
    customer_phone: str = Field(..., description="Телефон клиента")
    date: datetime = Field(..., description="Дата и время бронирования")
    guests_count: int = Field(..., ge=1, description="Количество гостей")
    status: BookingStatus = Field(default=BookingStatus.PENDING, description="Статус бронирования")
    notes: Optional[str] = Field(default=None, description="Дополнительные заметки")
    created_at: datetime = Field(default_factory=datetime.now, description="Дата создания")
    updated_at: datetime = Field(default_factory=datetime.now, description="Дата обновления")
    
    class Config:
        json_encoders = {
            datetime: lambda v: v.isoformat()
        }
    
    def to_message_text(self) -> str:
        """Форматирование бронирования для отправки в Telegram."""
        status_emoji = {
            BookingStatus.PENDING: "⏳",
            BookingStatus.CONFIRMED: "✅",
            BookingStatus.CANCELLED: "❌",
            BookingStatus.COMPLETED: "🎉"
        }
        
        return (
            f"{status_emoji[self.status]} **Новое бронирование**\n\n"
            f"👤 **Клиент:** {self.customer_name}\n"
            f"📞 **Телефон:** {self.customer_phone}\n"
            f"📅 **Дата:** {self.date.strftime('%d.%m.%Y %H:%M')}\n"
            f"👥 **Гостей:** {self.guests_count}\n"
            f"📝 **Статус:** {self.status.value.title()}\n"
        ) + (f"💬 **Заметки:** {self.notes}\n" if self.notes else "")
