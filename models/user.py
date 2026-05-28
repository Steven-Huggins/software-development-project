from sqlalchemy import Column, String, Integer, orm, Enum
from app.models.base import Base  # 用于在不同模块之间共享类
from app.models.base import db

class User(Base):
    __tablename__ = 'user'

    id = Column(Integer, primary_key=True, autoincrement=True)
    email = Column(String(50))
    _password = Column('password', String(100))
    utype = Column(Enum('Teacher', 'Student', 'Admin'), nullable=False)  # 只能是三种身份中的一种，不能为空

    def __init__(self, email, pwd, utype):
        super(User, self).__init__()
        self.email = email
        self._password = pwd
        self.utype = utype

    @property
    def password(self):
        return self._password
