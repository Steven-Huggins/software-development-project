from flask import Blueprint, render_template, request, jsonify
from flask import Flask, render_template, jsonify, request
from app.models.base import db
from flask_sqlalchemy import SQLAlchemy
from app.models import helpTopicElement
from app.models import helpTopic
from app.models import topicQA
from sqlalchemy import or_, and_, all_, any_
import re
from sqlalchemy import Column, String, Integer, orm
from app.models.helpTopic import Helptopic


topicBP = Blueprint('topic', __name__)  # 创建一个蓝图，将其绑定到app上


@topicBP.route('/topicsearch', methods=['GET', 'POST'])
def topicsearch():
    content = request.form.get('content', '').strip()  # 获取表单数据，并去除两边空白字符

    if content:  # 确保只有当content非空时执行查询
        # 使用ilike进行不区分大小写的部分匹配
        quotes = Helptopic.query.filter(Helptopic.title.ilike(f"%{content}%")).all()
    else:
        quotes = []  # 如果搜索内容为空，返回空列表以避免展示所有记录

    return render_template('topicsearch.html', quotes=quotes)



@topicBP.route('/get_coursetypes')
def get_coursetypes():
    coursetypes = Helptopic.query.with_entities(Helptopic.cousetype).distinct().all()
    return jsonify([{'name': ct.cousetype} for ct in coursetypes])

@topicBP.route('/get_topics/<string:coursetype>')
def get_topics(coursetype):
    topics = Helptopic.query.filter_by(cousetype=coursetype).distinct().all()  # Ensure distinct is correctly used
    return jsonify([{'name': topic.topic} for topic in topics])


@topicBP.route('/get_subtopics/<string:topic>')
def get_subtopics(topic):
    subtopics = Helptopic.query.filter_by(topic=topic).distinct().all()
    return jsonify([{'name': subtopic.subtopic} for subtopic in subtopics])

@topicBP.route('/get_helptopics/<string:subtopic>')
def get_helptopics(subtopic):
    helptopics = Helptopic.query.filter_by(subtopic=subtopic).all()
    return jsonify([{'question': ht.topicq, 'answer': ht.topica} for ht in helptopics])
