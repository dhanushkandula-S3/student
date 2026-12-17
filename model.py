from sqlalchemy import Column, Integer, String

from database import Base


class Student(Base):
    __tablename__ = "Student"

    id = Column(Integer, primary_key=True, index=True)
    name = Column(String(50), nullable=False)
    courseName = Column(String(50), nullable=False)
    html = Column(Integer, nullable=False)
    css = Column(Integer, nullable=False)
    javascript = Column(Integer, nullable=False)
    python = Column(Integer, nullable=False)
    react = Column(Integer, nullable=False)
    grade = Column(String(1), nullable=False, default="F")
    result = Column(String(4), nullable=False, default="Fail")

    @property
    def total(self) -> int:
        return self.html + self.css + self.javascript + self.python + self.react

    @property
    def avg(self) -> int:
        return self.total // 5