import sqlite3

from db.db_con import get_connection

def delete_grade(fio):
    try:
        con = get_connection()
        with con:
            c = con.cursor()
        c.execute('''
        DELETE FROM grades
        WHERE id_user = (SELECT id FROM student WHERE fio = ?)
        ''', (fio,))
        con.commit()
    except sqlite3.Error as error:
        print('Error with the SQLite in delete_grade', error)