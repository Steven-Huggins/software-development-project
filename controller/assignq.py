from app.models.AssignQues import AssignQ
from flask import Blueprint, render_template, request, jsonify
from flask import Flask, render_template, jsonify, request

assignqBP = Blueprint('assignq', __name__)  # 创建一个蓝图，将其绑定到app上


@assignqBP.route('/assignqsearch', methods=['GET', 'POST'])
def assignqsearch():
    search_type = request.form.get('searchType')
    content = request.form.get('content')
    if search_type == 'course':
        questions = AssignQ.query.filter(AssignQ.course.ilike(f'%{content}%')).all()
    elif search_type == 'category':
        questions = AssignQ.query.filter(AssignQ.category.ilike(f'%{content}%')).all()
    else:
        questions = []

    return render_template('assignqsearch.html', quotes=questions)
