from flask import render_template, url_for, flash, redirect, request
from app import app, db
from app.forms import LoginForm, RegistrationForm
from app.models import User, LearnContent, Practice, Exam, DataAnalysisProject
from flask_login import login_user, current_user, logout_user, login_required
import json

@app.route('/')
def home():
    return render_template('home.html')

@app.route('/login', methods=['GET', 'POST'])
def login():
    if current_user.is_authenticated:
        return redirect(url_for('home'))
    form = LoginForm()
    if form.validate_on_submit():
        user = User.query.filter_by(username=form.username.data).first()
        if user and user.password == form.password.data:
            login_user(user)
            return redirect(url_for('home'))
        else:
            flash('登录失败，请检查用户名和密码', 'danger')
    return render_template('login.html', form=form)

@app.route('/register', methods=['GET', 'POST'])
def register():
    if current_user.is_authenticated:
        return redirect(url_for('home'))
    form = RegistrationForm()
    if form.validate_on_submit():
        user = User(username=form.username.data, password=form.password.data)
        db.session.add(user)
        db.session.commit()
        flash('注册成功，请登录', 'success')
        return redirect(url_for('login'))
    return render_template('register.html', form=form)

@app.route('/logout')
def logout():
    logout_user()
    return redirect(url_for('home'))

@app.route('/learn')
def learn():
    contents = LearnContent.query.all()
    return render_template('learn.html', contents=contents)

@app.route('/practice')
def practice():
    practices = Practice.query.all()
    return render_template('practice.html', practices=practices)

@app.route('/exam')
def exam():
    exams = Exam.query.all()
    return render_template('exam.html', exams=exams)

@app.route('/data_analysis')
def data_analysis():
    projects = DataAnalysisProject.query.all()
    return render_template('data_analysis.html', projects=projects)

@app.route('/admin')
@login_required
def admin():
    if current_user.role != 'admin':
        return redirect(url_for('home'))
    return render_template('admin.html')
