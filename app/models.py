from sqlalchemy import Integer,String,Column,Float,DateTime
from datetime import datetime
from sqlalchemy.orm import declarative_base, Mapped, mapped_column
Base=declarative_base()

class Expense(Base):
    __tablename__ ='expense'

    id: Mapped[int] = mapped_column(primary_key=True)
    name: Mapped[str] = mapped_column(String)
    amount: Mapped[float] = mapped_column(Float)
    category: Mapped[str] = mapped_column(String)
    discount:Mapped[float]=mapped_column (String)
    created_at :Mapped[DateTime]=mapped_column(DateTime,default=datetime.utcnow)
    
