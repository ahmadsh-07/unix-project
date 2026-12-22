from flask import Flask, request, jsonify, render_template
import os
import sqlite3

app = Flask(__name__)
DB_PATH = os.path.join(os.path.dirname(os.path.abspath(__file__)), 'words.db')

@app.route('/')
def home():
    return render_template('index.html')

@app.route('/synonym', methods=['GET'])
def get_synonym():
    word = request.args.get('word', '').strip().lower()

    conn = sqlite3.connect(DB_PATH)
    cursor = conn.cursor()

    cursor.execute(
        'SELECT synonym FROM words WHERE word = ?',
        (word,)
    )

    result = cursor.fetchone()
    if result is None:
        cursor.execute(
            'SELECT word FROM words WHERE synonym = ? COLLATE NOCASE ORDER BY word LIMIT 1',
            (word,)
        )
        result = cursor.fetchone()

    conn.close()

    if result:
        return jsonify({'synonym': result[0]})
    else:
        return jsonify({'error': 'Word not found'}), 404

if __name__ == '__main__':
    app.run(host='0.0.0.0', port=8000)
