from sqlalchemy import Column, String, Integer, orm   # ORM是对象关系映射，管理数据库的工具
from app.models.user import User


class Teacher(User):
    __tablename__ = None  # 不要单独创建表,合并到父类

    def __init__(self, email, pwd):
        super().__init__(email, pwd, utype='Teacher')
