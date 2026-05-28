from sqlalchemy import Column, String, Integer, orm, Enum
from app.models.base import Base
from app.models.base import db

from app.models.base import Base  # 用于在不同模块之间共享类
from app.models.base import db
class HelpTopicElement(Base):
    title = Column(String(50))
    topicid = Column(Integer, primary_key=True,autoincrement=True)

    def __init__(self, t, tid) -> None:
        super(HelpTopicElement, self).__init__()
        self.title = t
        self.topicid = tid
