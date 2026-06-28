from flask import Flask, request, redirect, render_template
import mysql.connector
import os, time

app = Flask(__name__)

def get_db():
    # retry เพราะ MySQL อาจยังไม่พร้อมตอน Flask start
    for i in range(10):
        try:
            return mysql.connector.connect(
                host=os.environ.get('DB_HOST', 'db'),
                user=os.environ.get('DB_USER', 'root'),
                password=os.environ.get('DB_PASSWORD', 'secret'),
                database=os.environ.get('DB_NAME', 'guestbook')
            )
        except:
            print(f"DB not ready, retry {i+1}/10...")
            time.sleep(3)

def init_db():
    conn = get_db()
    cur = conn.cursor()
    cur.execute('''
        CREATE TABLE IF NOT EXISTS messages (
            id INT AUTO_INCREMENT PRIMARY KEY,
            name VARCHAR(100),
            message TEXT,
            created_at TIMESTAMP DEFAULT CURRENT_TIMESTAMP
        )
    ''')
    conn.commit()
    conn.close()

@app.route('/')
def index():
    conn = get_db()
    cur = conn.cursor(dictionary=True)
    cur.execute('SELECT * FROM messages ORDER BY created_at DESC')
    messages = cur.fetchall()
    conn.close()
    return render_template('index.html', messages=messages)

@app.route('/add', methods=['POST'])
def add():
    name = request.form['name']
    message = request.form['message']
    conn = get_db()
    cur = conn.cursor()
    cur.execute('INSERT INTO messages (name, message) VALUES (%s, %s)', (name, message))
    conn.commit()
    conn.close()
    return redirect('/')

if __name__ == '__main__':
    init_db()
    app.run(host='0.0.0.0', port=5005, debug=True)