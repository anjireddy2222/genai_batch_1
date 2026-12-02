from sqlalchemy import Integer, String
from sqlalchemy.orm import DeclarativeBase, Mapped, mapped_column

# table name: conv_messages
# columns: conv_id, ticket_id, message, message_from
class Base(DeclarativeBase):
    pass

class ConvMessages(Base):
    __tablename__ = "conv_messages"

    conv_id: Mapped[int] = mapped_column(primary_key=True)
    ticket_id: Mapped[int] = mapped_column(Integer)
    user_id: Mapped[int] = mapped_column(Integer)
    message: Mapped[str] = mapped_column(String(5000), nullable=True)
    message_from: Mapped[str] = mapped_column(String(200), nullable=True)






