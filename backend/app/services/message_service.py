"""Message Service - 业务逻辑层"""
from typing import List, Optional
from sqlalchemy.orm import Session
from app.models.models import Message
from app.schemas.schemas import MessageCreate


class MessageService:
    """留言服务类"""

    def __init__(self, db: Session):
        self.db = db

    def get_messages(
        self,
        skip: int = 0,
        limit: int = 10,
        status: Optional[str] = None
    ) -> tuple[List[Message], int]:
        """获取留言列表"""
        query = self.db.query(Message)

        if status:
            query = query.filter(Message.status == status)

        total = query.count()
        messages = query.order_by(Message.created_at.desc()).offset(skip).limit(limit).all()

        return messages, total

    def get_message_stats(self) -> dict:
        """获取留言统计"""
        total = self.db.query(Message).count()
        pending = self.db.query(Message).filter(Message.status == "pending").count()
        replied = self.db.query(Message).filter(Message.status == "replied").count()

        return {
            "total": total,
            "pending": pending,
            "replied": replied
        }

    def get_message_by_id(self, message_id: int) -> Optional[Message]:
        """通过ID获取留言"""
        return self.db.query(Message).filter(Message.id == message_id).first()

    def create_message(self, message: MessageCreate, ip_address: str) -> Message:
        """创建留言"""
        db_message = Message(**message.model_dump(), ip_address=ip_address)
        self.db.add(db_message)
        self.db.commit()
        self.db.refresh(db_message)
        return db_message

    def reply_message(self, message_id: int, reply: str) -> Optional[Message]:
        """回复留言"""
        db_message = self.get_message_by_id(message_id)
        if not db_message:
            return None

        db_message.reply = reply
        db_message.status = "replied"
        self.db.commit()
        return db_message

    def delete_message(self, message_id: int) -> bool:
        """删除留言"""
        db_message = self.get_message_by_id(message_id)
        if not db_message:
            return False

        self.db.delete(db_message)
        self.db.commit()
        return True


def get_message_service(db: Session) -> MessageService:
    """获取留言服务实例"""
    return MessageService(db)
