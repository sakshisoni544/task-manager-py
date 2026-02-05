import sqlite3

connection = None
cursor = None
def connect_db():
    global connection, cursor
    connection = sqlite3.connect('tasks.db',check_same_thread=False)
    cursor = connection.cursor()

    cursor.executescript('''
    drop table if exists tasks;
    create table tasks(id integer primary key autoincrement not null, title text, completed integer)                     
    ''')

def add_task(title, completed = 0):
    cursor.execute('insert into tasks(title, completed) values(?, ?)', (title, completed))
    connection.commit()
    return cursor.rowcount

def get_tasks():
    query = 'select * from tasks'
    result = []
    try:
     for data in cursor.execute(query):
        result.append({"id": data[0], "title": data[1], "completed": data[2]})
    except:
        return ({'error': 'no records found at the moment'})    
    return result

def update_task(id):
    cursor.execute('update tasks set completed = 1 where id = ?', (id,))
    connection.commit()
    return cursor.rowcount

def delete_task(id):
    cursor.execute('delete from tasks where id = ?', (id,))
    connection.commit()        
    return cursor.rowcount

def get_task(id):
    cursor.execute('select * from tasks where id=?', (id,))
    row = cursor.fetchone()
    if not row:
        return ({"error": f'Error fetching data for {id}'})    
    return ({"id": row[0], "title": row[1], "completed": row[2]})      
    
