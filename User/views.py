import os
import sqlite3
from django.shortcuts import render, redirect
from django.template import RequestContext
from django.contrib import messages
import pymysql
from django.http import HttpResponse
from django.conf import settings
from django.core.files.storage import FileSystemStorage
import numpy as np
import joblib

_USE_MYSQL = None

def get_db_connection():
    global _USE_MYSQL
    if _USE_MYSQL is None:
        import socket
        s = socket.socket(socket.AF_INET, socket.SOCK_STREAM)
        s.settimeout(0.2)
        try:
            s.connect(('127.0.0.1', 3306))
            s.close()
            _USE_MYSQL = True
        except Exception:
            _USE_MYSQL = False
            
    if _USE_MYSQL:
        try:
            return pymysql.connect(host='127.0.0.1', port=3306, user='root', password='', database='Intrusion', charset='utf8', connect_timeout=1)
        except Exception:
            pass
            
    db_path = os.path.join(settings.BASE_DIR, 'db.sqlite3')
    return sqlite3.connect(db_path)

def db_execute(cursor, query, params=None):
    if params is None:
        return cursor.execute(query)
    if 'sqlite' in type(cursor).__module__:
        query = query.replace('%s', '?')
    return cursor.execute(query, params)

def get_session_user():
    session_file = os.path.join(settings.BASE_DIR, 'session.txt')
    if os.path.exists(session_file):
        with open(session_file, 'r') as file:
            for line in file:
                return line.strip('\n')
    return ''

def set_session_user(username):
    session_file = os.path.join(settings.BASE_DIR, 'session.txt')
    with open(session_file, 'w') as file:
        file.write(username)

def clear_session_user():
    session_file = os.path.join(settings.BASE_DIR, 'session.txt')
    if os.path.exists(session_file):
        try:
            os.remove(session_file)
        except Exception:
            pass

model = None

def get_model():
    global model
    if model is None:
        model = joblib.load(os.path.join(settings.BASE_DIR, 'model.pkl'))
    return model

def getPostData():
    return ''


def Admin(request):
    return render(request, 'Admin.html', {})
       
def AdminLogin(request):
    if request.method == 'POST':
        username = request.POST.get('username', '').strip()
        password = request.POST.get('password', '').strip()
        if username == 'admin' and password == 'admin':
            request.session['admin'] = 'admin'
            context = {'data': 'welcome ' + username}
            return render(request, 'AdminScreen.html', context)
        else:
            context = {'data': 'login failed'}
            return render(request, 'Admin.html', context)
    return render(request, 'Admin.html', {})

def AdminScreen(request):
    if request.session.get('admin') != 'admin':
        return render(request, 'Admin.html', {'data': 'Please login as Admin'})
    return render(request, 'AdminScreen.html', {'data': 'welcome admin'})

def index(request):
    clear_session_user()
    if hasattr(request, 'session'):
        request.session.flush()
    return render(request, 'index.html', {})
       
def Accuracy(request):
    return render(request, 'Accuracy.html', {})

def Login(request):
    return render(request, 'Login.html', {})
       
def Register(request):
    return render(request, 'Register.html', {})

def ChangePassword(request):
    user = get_session_user()
    if not user:
        return render(request, 'Login.html', {'data': 'Please login first'})
    return render(request, 'ChangePassword.html', {})

def Prediction(request):
    return render(request, 'Prediction.html', {})

def ChangeMyPassword(request):
    if request.method == 'POST':
        password = request.POST.get('password', '').strip()
        user = get_session_user()
        if not user:
            return render(request, 'Login.html', {'data': 'Please login first'})
                        
        con = get_db_connection()
        with con:
            cur = con.cursor()
            db_execute(cur, "UPDATE register SET password=%s WHERE username=%s", (password, user))
            con.commit()
            
            status_data = ''
            db_execute(cur, "SELECT status FROM register WHERE username=%s", (user,))
            row = cur.fetchone()
            if row and row[0] != 'none':
                status_data = row[0]
                
        output = f'''<table border=0 align=center width=100%><tr><td><img src=/static/profiles/{user}.png width=200 height=200 onerror="this.src='/static/profiles/default.png'"></img></td><td><font size=3 color=black>{status_data}</font></td><td><font size=3 color=black>welcome : {user}</font></td></tr></table><br/><br/>'''
        context = {'data': output}
        return render(request, 'UserScreen.html', context)
    return render(request, 'ChangePassword.html', {})

def EditProfile(request):
    user = get_session_user()
    if not user:
        return render(request, 'Login.html', {'data': 'Please login first'})
    username = user
    password = ''
    contact = ''
    email = ''
    address = ''
    con = get_db_connection()
    with con:
        cur = con.cursor()
        db_execute(cur, "SELECT username, password, contact, email, address FROM register WHERE username=%s", (user,))
        row = cur.fetchone()
        if row:
            username = row[0]
            password = row[1]
            contact = row[2]
            email = row[3]
            address = row[4]
    output = f'''<tr><td><b>Username</b></td><td><input type=text name=username style="font-family: Comic Sans MS" size=30 value="{username}" readonly></td></tr>
<tr><td><b>Password</b></td><td><input type=password name=password style="font-family: Comic Sans MS" size=30 value="{password}"></td></tr>
<tr><td><b>Contact&nbsp;No</b></td><td><input type=text name=contact style="font-family: Comic Sans MS" size=20 value="{contact}"></td></tr>
<tr><td><b>Email&nbsp;ID</b></td><td><input type=text name=email style="font-family: Comic Sans MS" size=40 value="{email}"></td></tr>
<tr><td><b>Address</b></td><td><input type=text name=address style="font-family: Comic Sans MS" size=60 value="{address}"></td></tr>'''
    context = {'data': output}
    return render(request, 'EditProfile.html', context)    

def Signup(request):
    if request.method == 'POST':
        username = request.POST.get('username', '').strip()
        password = request.POST.get('password', '').strip()
        contact = request.POST.get('contact', '').strip()
        email = request.POST.get('email', '').strip()
        address = request.POST.get('address', '').strip()
        myfile = request.FILES.get('image')

        if not username or not password:
            return render(request, 'Register.html', {'data': 'Username and password are required'})

        con = get_db_connection()
        with con:
            cur = con.cursor()
            db_execute(cur, "SELECT COUNT(*) FROM register WHERE username=%s", (username,))
            if cur.fetchone()[0] > 0:
                return render(request, 'Register.html', {'data': 'Username already exists. Please choose a different username.'})

            if myfile:
                profile_dir = os.path.join(settings.BASE_DIR, 'User', 'static', 'profiles')
                os.makedirs(profile_dir, exist_ok=True)
                profile_path = os.path.join(profile_dir, username + '.png')
                with open(profile_path, 'wb+') as destination:
                    for chunk in myfile.chunks():
                        destination.write(chunk)

            db_execute(cur, "INSERT INTO register(username, password, contact, email, address, status) VALUES(%s, %s, %s, %s, %s, 'none')",
                       (username, password, contact, email, address))
            con.commit()
            return render(request, 'Register.html', {'data': 'Signup Process Completed'})
    return render(request, 'Register.html', {})

def EditMyProfile(request):
    if request.method == 'POST':
        user = get_session_user()
        username = request.POST.get('username', user).strip()
        password = request.POST.get('password', '').strip()
        contact = request.POST.get('contact', '').strip()
        email = request.POST.get('email', '').strip()
        address = request.POST.get('address', '').strip()
        myfile = request.FILES.get('image')

        if myfile:
            profile_dir = os.path.join(settings.BASE_DIR, 'User', 'static', 'profiles')
            os.makedirs(profile_dir, exist_ok=True)
            profile_path = os.path.join(profile_dir, username + '.png')
            with open(profile_path, 'wb+') as destination:
                for chunk in myfile.chunks():
                    destination.write(chunk)
      
        con = get_db_connection()
        with con:
            cur = con.cursor()
            db_execute(cur, "UPDATE register SET password=%s, contact=%s, email=%s, address=%s WHERE username=%s",
                       (password, contact, email, address, username))
            con.commit()

            status_data = ''
            db_execute(cur, "SELECT status FROM register WHERE username=%s", (username,))
            row = cur.fetchone()
            if row and row[0] != 'none':
                status_data = row[0]
            
        output = f'''<table border=0 align=center width=100%><tr><td><img src=/static/profiles/{username}.png width=200 height=200 onerror="this.src='/static/profiles/default.png'"></img></td><td><font size=3 color=black>{status_data}</font></td><td><font size=3 color=black>welcome : {username}</font></td></tr></table><br/><br/>'''
        context = {'data': output}
        return render(request, 'UserScreen.html', context)
    return redirect('EditProfile')
        
def UserLogin(request):
    if request.method == 'POST':
        username = request.POST.get('username', '').strip()
        password = request.POST.get('password', '').strip()
        status_data = ''
        con = get_db_connection()
        with con:
            cur = con.cursor()
            db_execute(cur, "SELECT username, password, status FROM register WHERE username=%s AND password=%s", (username, password))
            row = cur.fetchone()
            if row:
                if row[2] != 'none':
                    status_data = row[2]
                set_session_user(username)
                request.session['user'] = username
                output = f'''<table border=0 align=center width=100%><tr><td><img src=/static/profiles/{username}.png width=200 height=200 onerror="this.src='/static/profiles/default.png'"></img></td><td><font size=3 color=black>{status_data}</font></td><td><font size=3 color=black>welcome : {username}</font></td></tr></table><br/><br/>'''
                context = {'data': output}
                return render(request, 'UserScreen.html', context)
            else:
                context = {'data': 'Invalid login details'}
                return render(request, 'Login.html', context)
    return render(request, 'Login.html', {})

def ViewUsers(request):
    strdata = '<table border=1 align=center width=50%><tr><th>User Name</th><th>Email</th><th>Address</th><th>Contact</th><th>Image</th></tr>'
    con = get_db_connection()
    with con:
        cur = con.cursor()
        db_execute(cur, "SELECT username, email, address, contact FROM register")
        rows = cur.fetchall()
        for row in rows: 
            strdata += f'<tr><td>{row[0]}</td><td>{row[1]}</td><td>{str(row[2])}</td><td>{str(row[3])}</td><td><img src=/static/profiles/{row[0]}.png width=200 height=200 onerror="this.src=\'/static/profiles/default.png\'"></img></td></tr>'
    strdata += '</table><br/><br/>'
    context = {'data': strdata}
    return render(request, 'Viewusers.html', context)
            
def ViewUser(request):
    user = get_session_user()
    if not user:
        return render(request, 'Login.html', {'data': 'Please login first'})
    output = ''
    con = get_db_connection()
    with con:
        cur = con.cursor()
        db_execute(cur, "SELECT username, email, address, contact FROM register WHERE username=%s", (user,))
        row = cur.fetchone()
        if row:
            output = f'''<table border=1 align=center width=50%><tr><th>User Name</th><th>Email</th><th>Address</th><th>Contact</th><th>Image</th></tr><tr><td>{row[0]}</td><td>{row[1]}</td><td>{str(row[2])}</td><td>{str(row[3])}</td><td><img src=/static/profiles/{user}.png width=200 height=200 onerror="this.src=\'/static/profiles/default.png\'"></img></td></tr></table><br/><br/>'''
    if not output:
        output = '<p align=center>No profile found</p>'
    context = {'data': output}
    return render(request, 'Viewuser.html', context)
               
def HomePage(request):
    user = get_session_user()
    if user:
        status_data = ''
        con = get_db_connection()
        with con:
            cur = con.cursor()
            db_execute(cur, "SELECT status FROM register WHERE username=%s", (user,))
            row = cur.fetchone()
            if row and row[0] != 'none':
                status_data = row[0]
        output = f'''<table border=0 align=center width=100%><tr><td><img src=/static/profiles/{user}.png width=200 height=200 onerror="this.src='/static/profiles/default.png'"></img></td><td><font size=3 color=black>{status_data}</font></td><td><font size=3 color=black>welcome : {user}</font></td></tr></table><br/><br/>'''
        context = {'data': output}
        return render(request, 'UserScreen.html', context)
    return render(request, 'Login.html', {'data': 'Please login first'})

def to_float(val, default=0.0):
    try:
        val_str = str(val).strip()
        return float(val_str) if val_str else default
    except (ValueError, TypeError):
        return default

def Predict(request):
    context = {}

    if request.method == 'POST':
        model = get_model()

        int_features = [
            to_float(request.POST.get('attack', 0)),
            to_float(request.POST.get('count', 0)),
            to_float(request.POST.get('dst_host_diff_srv_rate', 0)),
            to_float(request.POST.get('dst_host_same_src_port_rate', 0)),
            to_float(request.POST.get('dst_host_same_srv_rate', 0)),
            to_float(request.POST.get('dst_host_srv_count', 0)),
            to_float(request.POST.get('flag', 0)),
            to_float(request.POST.get('last_flag', 0)),
            to_float(request.POST.get('logged_in', 0)),
            to_float(request.POST.get('same_srv_rate', 0)),
            to_float(request.POST.get('serror_rate', 0)),
            to_float(request.POST.get('service_http', 0)),
        ]

        if int_features[0] == 0:
            f_features = [0, 0, 0] + int_features[1:]
        elif int_features[0] == 1:
            f_features = [1, 0, 0] + int_features[1:]
        elif int_features[0] == 2:
            f_features = [0, 1, 0] + int_features[1:]
        else:
            f_features = [0, 0, 1] + int_features[1:]

        if f_features[6] == 0:
            fn_features = f_features[:6] + [0, 0] + f_features[7:]
        elif f_features[6] == 1:
            fn_features = f_features[:6] + [1, 0] + f_features[7:]
        else:
            fn_features = f_features[:6] + [0, 1] + f_features[7:]

        final_features = [np.array(fn_features)]
        predict = model.predict(final_features)
        pred_val = int(predict[0]) if hasattr(predict, '__len__') else int(predict)

        if pred_val == 0:
            output = 'Normal'
        elif pred_val == 1:
            output = 'DOS'
        elif pred_val == 2:
            output = 'PROBE'
        elif pred_val == 3:
            output = 'R2L'
        else:
            output = 'U2R'

        context = {'data': 'Predicted Result:' + output}

    return render(request, 'Predict.html', context)