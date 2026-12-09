from sqlalchemy import String, Integer

from database import Base
from sqlalchemy.orm import Mapped, mapped_column

class Link(Base):

    __tablename__ = 'links'

    short_code: Mapped[str] = mapped_column(String, unique=True, primary_key=True, nullable=False, index=True)
    url: Mapped[str] = mapped_column(String, nullable=False, index=True, unique=True)
    count: Mapped[int] = mapped_column(Integer, default=0, nullable=False)

