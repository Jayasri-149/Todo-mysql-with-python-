from flask import Flask, render_template, request, redirect
import mysql.connector

app = Flask(__name__)

# Database connection
mydb = mysql.connector.connect(
    host="localhost",
    user="root",
    password="Password",
    database="todoapp"
)
mycursor = mydb.cursor()

# Backend functions
def insert(title, des):
    sql = "INSERT INTO tasks (title, content) VALUES (%s,%s)"
    val = (title, des)
    mycursor.execute(sql, val)
    mydb.commit()

def delete(id):
    sql = "DELETE FROM tasks WHERE id=%s"
    mycursor.execute(sql, (id,))
    mydb.commit()

def update(id):
    sql = "UPDATE tasks SET status='Completed' WHERE id=%s"
    mycursor.execute(sql, (id,))
    mydb.commit()

def get_all_tasks():
    mycursor.execute("SELECT * FROM tasks")
    return mycursor.fetchall()

# Routes
@app.route('/')
def index():
    tasks = get_all_tasks()
    return render_template('index.html', tasks=tasks)

@app.route('/add', methods=['POST'])
def add_task():
    title = request.form['title']
    content = request.form['content']
    insert(title, content)
    return redirect('/')

@app.route('/delete/<int:id>')
def delete_task(id):
    delete(id)
    return redirect('/')

@app.route('/update/<int:id>')
def update_task(id):
    update(id)
    return redirect('/')

if __name__ == "__main__":
    app.run(debug=True)
