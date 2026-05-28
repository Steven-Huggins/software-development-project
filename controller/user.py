from flask import Blueprint, render_template, request, jsonify
from app.models.base import db
from app.models.student import Student
from app.models.teacher import Teacher
from app.models.admin import Admin
from app.models.user import User
from sqlalchemy import or_, and_, all_, any_
import re


userBP = Blueprint('user', __name__)  # 创建一个蓝图，将其绑定到app上

@userBP.route('/register', methods=['GET', 'POST'])
def register():
    if request.method == 'GET':
        return render_template('register.html')
    elif request.method == 'POST':

        email = request.form.get('email')
        _password = request.form.get('password1')
        __password = request.form.get('password2')

        pattern1 = r'@mail\.uic\.edu\.cn$'  # 正则检查，表示用户注册的账号是学生账号
        pattern2 = r'@uic\.edu\.cn$'  # 正则检查，表示用户注册的账号是教师账号

        if _password == __password:
            if re.search(pattern1, email):
                with db.auto_commit():
                    student = Student(email, _password)
                    db.session.add(student)
                return 'Register success'
                # return render_template('**.html',title='Success Register')  # 注册成功返回到哪个页面呢，需要改进

            elif re.search(pattern2, email):
                with db.auto_commit():
                    teacher = Teacher(email, _password)
                    db.session.add(teacher)
                return 'Register success'
                # return render_template('**.html',title='Success Register')  # 注册成功返回到哪个页面呢，需要改进

            else:  # 输入的不是UIC邮箱，不能注册
                return 'Your email address has no registration rights'
                # return render_template('**.html',title='Fail Register')  # 注册失败返回到哪个页面呢，需要改进
        else:
            return 'Ensure that the two passwords are the same!'
            # return render_template('**.html',title='Fail Register')
    else:
        return 'Fail to register'


@userBP.route('/login', methods=['GET', 'POST'])
def login():
    if request.method == 'GET':
        return render_template('login.html')
    elif request.method == 'POST':
        email = request.form.get('email')
        _password = request.form.get('password')
        identify = request.form.get('usertype')  # 表单中，usertype是name属性， identify是value属性

        if identify == 'teacher':
            result = Teacher.query.filter(
                and_(Teacher.email == email, Teacher._password == _password, Teacher.utype == identify)).first()
            if result:
                return 'Teacher Login Success'
                # return render_template('**.html', title='Success Login')   # 去教师的主页
            else:
                return 'User not exists!'
                # return render_template('login.html')
        elif identify == 'student':
            result = Student.query.filter(
                and_(Student.email == email, Student._password == _password, Student.utype == identify)).first()
            if result:
                return 'Student Login Success'
                # return render_template('**.html', title='Success Login')   # 去学生的主页
            else:
                return 'User not exists!'
                # return render_template('login.html')
        elif identify == 'admin':
            result = Admin.query.filter(
                and_(Admin.email == email, Admin._password == _password, Admin.utype == identify)).first()
            if result:
                return 'Administrator Login Success'
                # return render_template('**.html', title='Success Login')   # 去管理员的主页
            else:
                return 'User not exists!'
                # return render_template('login.html')
        else:
            return 'Please choose your identity!'

    else:
        return "Error to submit form"
