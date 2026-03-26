from flask import Flask, render_template, request
import mysql.connector

app=Flask(__name__)

db=mysql.connector.connect(
    host="localhost",
    user="root",
    password="Alpha@1234",
    database="flask1"
)

@app.route('/test-db')
def test_db():
    cuser=db.cursor()
    cuser.execute("SELECT 1")
    return "Database connection successful"

@app.route('/')
def home():
    cuser=db.cursor()
    cuser.execute("SELECT * FROM news")
    items=cuser.fetchall()
    return render_template('index.html', items=items)

@app.route('/about')

def about():
    return "<h1 align=center>This is the about page</h1>"

@app.route('/add', methods=['POST'])
def add_item():
    # Collecting data from the form

    name=request.form['name']
    desk=request.form['desk']

    # Inserting data into the database
    cuser=db.cursor()
    cuser.execute("INSERT INTO news (name, desk) VALUES (%s, %s)", (name, desk))
    db.commit()
    return "<script>alert('Item added successfully');</script>"


if __name__ == '__main__':
    app.run(debug=True)
