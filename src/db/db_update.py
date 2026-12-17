import sqlite3

from db.db_con import get_connection

def methods_update_info(new_info, method_name):
    try:
        con = get_connection()
        with con:
            c = con.cursor()
        c.execute('''
        UPDATE methods
        SET info = ?
        WHERE name = ?
        ''', (new_info, method_name))
        con.commit()
    except sqlite3.Error as error:
        print('Error with the SQLite in methods_update_info', error)

def student_update_info(column, info, fio):
    try:
        con = get_connection()
        with con:
            c = con.cursor()
        c.execute(f'''
        UPDATE student
        SET {column} = ?
        WHERE fio = ?
        ''', (info, fio))
        con.commit()
    except sqlite3.Error as error:
        print('Error with the SQLite in student_update_info', error)