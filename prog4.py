from flask import Flask, request, jsonify
import sqlite3
app = Flask(__name__)
def init_db():
    conn = sqlite3.connect('students.db')
    conn.execute('''CREATE TABLE IF NOT EXISTS students (
        id INTEGER PRIMARY KEY AUTOINCREMENT,
        name TEXT NOT NULL,
        email TEXT NOT NULL,
        age INTEGER
    )''')
    conn.close()
@app.route('/students/<int:id>', methods=['PUT'])
def update_student(id):
    data = request.get_json()
    conn = sqlite3.connect('students.db')
    cur = conn.cursor()
    cur.execute("UPDATE students SET name = ? WHERE id = ?",
                (data['name'], id))
    conn.commit()
    conn.close()
    return jsonify({"message": "Student updated"})
@app.route('/students/<int:id>', methods=['DELETE'])
def delete_student(id):
    conn = sqlite3.connect('students.db')
    cur = conn.cursor()
    cur.execute("DELETE FROM students WHERE id = ?", (id,))
    conn.commit()
    conn.close()
    return jsonify({"message": "Student deleted"})
if __name__ == '__main__':
    init_db()
    app.run(debug=True)
