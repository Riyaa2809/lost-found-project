from flask import Flask, render_template, request, redirect
import sqlite3

app = Flask(__name__)

# Initialize Database
def init_db():
    conn = sqlite3.connect('database.db')
    c = conn.cursor()
    c.execute('''CREATE TABLE IF NOT EXISTS items
                 (id INTEGER PRIMARY KEY AUTOINCREMENT,
                  name TEXT,
                  description TEXT,
                  type TEXT)''')
    conn.commit()
    conn.close()

init_db()

# Home Page
@app.route('/')
def home():
    conn = sqlite3.connect('database.db')
    c = conn.cursor()
    c.execute("SELECT * FROM items")
    items = c.fetchall()
    conn.close()
    return render_template('home.html', items=items)

# Lost Item
@app.route('/lost', methods=['GET', 'POST'])
def lost():
    if request.method == 'POST':
        name = request.form['name']
        desc = request.form['desc']

        if name == "" or desc == "":
            return render_template('lost.html', message="Please fill all fields!")

        conn = sqlite3.connect('database.db')
        c = conn.cursor()
        c.execute("INSERT INTO items (name, description, type) VALUES (?, ?, ?)",
                  (name, desc, 'lost'))
        conn.commit()
        conn.close()

        return redirect('/')
    return render_template('lost.html')

# Found Item
@app.route('/found', methods=['GET', 'POST'])
def found():
    if request.method == 'POST':
        name = request.form['name']
        desc = request.form['desc']

        if name == "" or desc == "":
            return render_template('found.html', message="Please fill all fields!")

        conn = sqlite3.connect('database.db')
        c = conn.cursor()
        c.execute("INSERT INTO items (name, description, type) VALUES (?, ?, ?)",
                  (name, desc, 'found'))
        conn.commit()
        conn.close()

        return redirect('/')
    return render_template('found.html')

# Delete / Claim Item
@app.route('/delete/<int:id>')
def delete(id):
    conn = sqlite3.connect('database.db')
    c = conn.cursor()
    c.execute("DELETE FROM items WHERE id=?", (id,))
    conn.commit()
    conn.close()
    return redirect('/')

if __name__ == '__main__':
    app.run(debug=True)