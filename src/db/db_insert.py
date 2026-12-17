from db.db_con import get_connection

def student_insert(fio, age, phone, height):
    try:
        con = get_connection()
        with con:
            c = con.cursor()
        c.execute('''
        INSERT INTO student(fio, age, phone, height) VALUES (?, ?, ?, ?)
        ''', (fio, age, phone, height))
        con.commit()
    except sqlite3.Error as error:
        print('Ошибка при работе с SQLite', error)

def lesson_insert(name):
    try:
        con = get_connection()
        with con:
            c = con.cursor()
        c.execute('''
        INSERT INTO lesson(name) VALUES (?)
        ''', (name,))
        con.commit()
    except sqlite3.Error as error:
        print('Ошибка при работе с SQLite', error)

def login_psw_role_insert(login, psw, role, id_user):
    try:
        con = get_connection()
        with con:
            c = con.cursor()
        c.execute('''
        INSERT INTO login_psw_role(
        login, psw, role, id_user) VALUES (?, ?, ?,
        (select id from student where fio = ?)
        )
        ''', (login, psw, role, id_user))
        con.commit()
    except sqlite3.Error as error:
        print('Ошибка при работе с SQLite', error)

def grades_insert(result, id_lesson, id_user):
    try:
        con = get_connection()
        with con:
            c = con.cursor()
        c.execute('''
        INSERT INTO grades(result, id_lesson, id_user) VALUES (?,
        (SELECT id FROM lesson WHERE name = ?),
        (SELECT id FROM student WHERE fio = ?))
        ''', (result, id_lesson, id_user))
        con.commit()
    except sqlite3.Error as error:
        print('Ошибка при работе с SQLite', error)

def data_types_insert(type):
    try:
        con = get_connection()
        with con:
            c = con.cursor()
        c.execute('''
        INSERT INTO data_types(type) VALUES (?)
        ''', (type,))
        con.commit()
    except sqlite3.Error as error:
        print('Ошибка при работе с SQLite', error)

def methods_insert(info, name, id_type):
    try:
        con = get_connection()
        with con:
            c = con.cursor()
        c.execute('''
        INSERT INTO methods(info, name, id_type) VALUES (?, ?,
        (SELECT id FROM data_types WHERE type = ?))
        ''', (info, name, id_type))
        con.commit()
    except sqlite3.Error as error:
        print('Ошибка при работе с SQLite', error)

#if __name__ == '__main__':
# ------student------
    #for name, value in dict_group.items():
        #d = {name: []}
        #for i in value.values():
            #if type(i) != dict:
                #d[name].append(i)
        #student_insert([i for i in d][0], d[name][0], d[name][1], d[name][2])

# ------login_psw_role------
    #for name, value in dict_group.items():
        #psw = value['телефон']
        #login_psw_role_insert(name, psw, 'user', name)

# ------lessons------
    #lessons = {}
    #for name, value in dict_group.items():
        #lesson = value['оценки']
        #for i in lesson:
            #lessons.setdefault(i, [])

    #for k in lessons:
        #lesson_insert(k)

# ------grades------
    #predmets = {}
    #for name, value in dict_group.items():
        #predmet = value['оценки']
        #for k, v in predmet.items():
            #for i in v:
                #grades_insert(i, k, name)

# ------data_types------
    #for name in data_types.keys():
       #data_types_insert(name)

# ------methods------
    #for name, value in data_types.items():
        #for name_method, info in value.items():
            #methods_insert(info, name_method, name)











