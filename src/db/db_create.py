from db_con import get_connection

def student():
    con = get_connection()
    with con:
        c = con.cursor()
    c.execute('''
    CREATE TABLE IF NOT EXISTS student
	(id INTEGER PRIMARY KEY AUTOINCREMENT,
	fio TEXT NOT NULL,
	age INTEGER NOT NULL,
	phone TEXT UNIQUE NOT NULL,
	height INTEGER NOT NULL)
    ''')
    con.commit()

def lesson():
    con = get_connection()
    with con:
        c = con.cursor()
    c.execute('''
    CREATE TABLE IF NOT EXISTS lesson
	(id INTEGER PRIMARY KEY AUTOINCREMENT,
	name TEXT UNIQUE NOT NULL)
    ''')
    con.commit()

def data_types():
    con = get_connection()
    with con:
        c = con.cursor()
    c.execute('''
    CREATE TABLE IF NOT EXISTS data_types
	(id INTEGER PRIMARY KEY AUTOINCREMENT,
	type TEXT UNIQUE NOT NULL)
    ''')
    con.commit()

def methods():
    con = get_connection()
    with con:
        c = con.cursor()
    c.execute('''
    CREATE TABLE IF NOT EXISTS methods
	(id INTEGER PRIMARY KEY AUTOINCREMENT,
	info TEXT,
	name TEXT,
	id_type INTEGER NOT NULL,
	FOREIGN KEY (id_type) REFERENCES data_types(id))
    ''')
    con.commit()

def login_psw_role():
    con = get_connection()
    with con:
        c = con.cursor()
    c.execute('''
    CREATE TABLE IF NOT EXISTS login_psw_role
	(id INTEGER PRIMARY KEY AUTOINCREMENT,
	login TEXT NOT NULL,
	psw TEXT,
	role TEXT,
	id_user INTEGER NOT NULL,
	FOREIGN KEY (id_user) REFERENCES student(id))
    ''')
    con.commit()

def grades():
    con = get_connection()
    with con:
        c = con.cursor()
    c.execute('''
    CREATE TABLE IF NOT EXISTS grades
	(id INTEGER PRIMARY KEY AUTOINCREMENT,
	result TEXT,
	id_lesson INTEGER NOT NULL,
	id_user INTEGER NOT NULL,
	FOREIGN KEY (id_lesson) REFERENCES lesson(id),
	FOREIGN KEY (id_user) REFERENCES student(id))
    ''')
    con.commit()

# if __name__ == '__main__':
