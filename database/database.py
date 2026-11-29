import sqlite3

def get_connection():
    conn=sqlite3.connect("users.db")
    return conn

def create_table():
    connection=get_connection()
    cursor=connection.cursor()
    cursor.execute('''

    CREATE TABLE IF NOT EXISTS users
    (
    id INTEGER PRIMARY KEY AUTOINCREMENT,
    name VARCHAR(50) NOT NULL,
    email VARCHAR(50) UNIQUE NOT NULL,
    password TEXT NOT NULL
    )
    
    ''')
    connection.commit()
    connection.close()

def signup_user(name,email,password):
    connection=get_connection()
    cursor=connection.cursor()

    try:   
        cursor.execute('''
        INSERT INTO users(name,email,password)
        VALUES(?,?,?)
        ''',(name,email,password))

        connection.commit()
        return True

    except sqlite3.IntegrityError:
        return False
    
    finally:
        connection.close()

def login_user(email,password):
    connection=get_connection()
    cursor=connection.cursor()

    cursor.execute('''

    SELECT * FROM users
    WHERE email=? AND password=?
    ''',(email,password))
    user=cursor.fetchone()
    connection.close()
    return user

create_table()