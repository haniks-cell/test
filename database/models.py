from sqlalchemy.orm import DeclarativeBase, Mapped, mapped_column
from sqlalchemy import Integer, String, ForeignKey

class Base(DeclarativeBase):
    pass

class Group(Base):
    __tablename__ = "groups"
    tid: Mapped[int] = mapped_column(primary_key=True, autoincrement=True, index=True)
    name: Mapped[str] = mapped_column(String(80))

class Product(Base):
    __tablename__ = "products"

    tid: Mapped[int] = mapped_column(primary_key=True, autoincrement=True, index=True)
    # idname: Mapped[int] = mapped_column(ForeignKey('groups.tid', ondelete='CASCADE'))
    body: Mapped[str] = mapped_column(String(150))


    def __repr__(self):
        return super().__repr__()
