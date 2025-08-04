from sqlalchemy import BigInteger, DateTime, Boolean

from sqlalchemy.orm import Mapped, mapped_column

from bot.db.base import BaseModel


class User(BaseModel):
    user_id: Mapped[int] = mapped_column(BigInteger, unique=True, nullable=False)
    fullname: Mapped[str] = mapped_column(nullable=False)
    phone_number: Mapped[str] = mapped_column(nullable=False, unique=True)
    is_paid: Mapped[bool] = mapped_column(nullable=False, default=False)

    def __repr__(self) -> str:
        return (f'user_id: {self.user_id}\n'
                f'fullname: {self.fullname}\n'
                f'phone_num: {self.phone_number}\n'
                f'is_paid: {self.is_paid}')
    
    def __eq__(self, __o: object) -> bool:
        if __o._sa_class_manager.class_ is not User:
            return NotImplemented
        return (
            self.user_id == __o.user_id
            and self.phone_number == __o.phone_number
        )

    def __ne__(self, __o: object) -> bool:
        if __o._sa_class_manager.class_ is not User:
            return NotImplemented
        return not (
            self.user_id == __o.user_id
            and self.phone_number == __o.phone_number
        )
