import sqlite3

from db.db_con import get_connection


def student_select_all():
    try:
        con = get_connection()
        with con:
            c = con.cursor()
        res = c.execute('''
        SELECT * FROM student
        ''')
        res = res.fetchall()
        if not res:
            print('No datas')
            return False
        return res
    except sqlite3.Error as error:
        print('Error with the SQLite in student_select_all', error)

def student_select_one(fio):
    try:
        con = get_connection()
        with con:
            c = con.cursor()
        res = c.execute('''
        SELECT student.*, lesson.name, grades.result
        FROM student
        JOIN grades ON student.id = grades.id_user
        JOIN lesson ON grades.id_lesson = lesson.id
        WHERE student.fio = ?
        GROUP BY lesson.id, grades.id
        ''', (fio,))
        res = res.fetchall()
        if not res:
            print('No datas')
            return False
        return res
    except sqlite3.Error as error:
        print('Error with the SQLite in student_select_one', error)

def lesson_select_all():
    try:
        con = get_connection()
        with con:
            c = con.cursor()
        res = c.execute('''
        SELECT * FROM lesson
        ''')
        res = res.fetchall()
        if not res:
            print('No datas')
            return False
        return res
    except sqlite3.Error as error:
        print('Error with the SQLite in lesson_select_all', error)

def data_types_select_all():
    try:
        con = get_connection()
        with con:
            c = con.cursor()
        res = c.execute('''
        SELECT * FROM data_types
        ''')
        res = res.fetchall()
        if not res:
            print('No datas')
            return False
        return res
    except sqlite3.Error as error:
        print('Error with the SQLite in data_types_select_all', error)

def methods_select_all():
    try:
        con = get_connection()
        with con:
            c = con.cursor()
        res = c.execute('''
        SELECT * FROM methods
        ''')
        res = res.fetchall()
        if not res:
            print('No datas')
            return False
        return res
    except sqlite3.Error as error:
        print('Error with the SQLite in methods_select_all', error)

def methods_select_one(name):
    try:
        con = get_connection()
        with con:
            c = con.cursor()
        res = c.execute('''
        SELECT * FROM methods
        WHERE id_type = (SELECT id FROM data_types WHERE type = ?)
        ''', (name,))
        res = res.fetchall()
        if not res:
            print('No datas')
            return False
        return res
    except sqlite3.Error as error:
        print('Error with the SQLite in methods_select_one', error)

def methods_select_info(type,method):
    try:
        con = get_connection()
        with con:
            c = con.cursor()
        res = c.execute('''
        SELECT methods.name, methods.info, data_types.type
        FROM methods
        JOIN data_types ON methods.id_type = data_types.id
        WHERE data_types.type = ? AND methods.name = ?
        ''', (type, method))
        res = res.fetchall()
        if not res:
            print('No datas')
            return False
        return res
    except sqlite3.Error as error:
        print('Error with the SQLite in methods_select_one', error)

def login_psw_role_select_one(login):
    try:
        con = get_connection()
        with con:
            c = con.cursor()
        res = c.execute('''
        SELECT * FROM login_psw_role WHERE login = ?
        ''', (login,))
        res = res.fetchall()
        if not res:
            print('No datas')
            return False
        return res
    except sqlite3.Error as error:
        print('Error with the SQLite in login_psw_role_select_one', error)

def grades_select_all():
    try:
        con = get_connection()
        with con:
            c = con.cursor()
        res = c.execute('''
        SELECT * FROM grades
        ''')
        res = res.fetchall()
        if not res:
            print('No datas')
            return False
        return res
    except sqlite3.Error as error:
        print('Error with the SQLite in grades_select_all', error)


