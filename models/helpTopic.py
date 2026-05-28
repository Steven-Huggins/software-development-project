from sqlalchemy import Column, String, Integer, orm
from app.models.base import Base  # 用于在不同模块之间共享类

class Helptopic(Base):
    __tablename__ = 'helptopic'
    title = Column(String(50))
    cousetype =Column(String(30))
    topicid = Column(Integer, primary_key=True, autoincrement=True, comment='ID')
    topic = Column(String(50))
    subtopic = Column(String(50))
    topicq = Column(String(100))
    topica = Column(String(100))
    def __init__(self,t, tid,topic, subtop,course, topicq,topica) -> None:
        super(Helptopic, self).__init__()
        self.topic = topic
        self.title = t
        self.topicid = tid
        self.subtopic = subtop
        self.cousetype = course
        self.topicq = topicq
        self.topica = topica

