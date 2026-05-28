from sqlalchemy import Column, String, Integer, ForeignKey
from app.models.base import Base


class AssignQ(Base):
    __tablename__ = 'assignq'
    course = Column(String(50))
    id = Column(Integer, primary_key=True, autoincrement=True)
    qCode = Column(Integer)
    qText = Column(String(50))
    category = Column(String(30))
    vCode = Column(Integer)
    vText = Column(String(50))
    course_id = Column(Integer)
    LLM_Name = Column(String(20))
    LLMAnswerImg = Column(String(50))
    LLM_Score = Column(Integer)
    comments = Column(String(100))
    def __init__(self, qcode, qtext, cat, vcode, vtext, courseid, cname, llmname, llmimg, llmscore, comment) -> None:
        super(AssignQ, self).__init__()
        self.qCode = qcode
        self.qText = qtext
        self.category = cat
        self.vCode = vcode
        self.vText = vtext
        self.course_id = courseid
        self.course = cname
        self.LLM_Name = llmname
        self.LLMAnswerImg = llmimg
        self.LLM_Score = llmscore
        self.comments = comment
