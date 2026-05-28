from app.models.AssignQues import AssignQ
from flask import Blueprint, render_template, request, jsonify
from flask import Flask, render_template, jsonify, request

detailsBP = Blueprint('details', __name__)

@detailsBP.route('/question_detail/<qCode>')
def question_detail(qCode):
    question = AssignQ.query.filter_by(qCode=qCode).first()
    return render_template('question_detail.html', question=question)
