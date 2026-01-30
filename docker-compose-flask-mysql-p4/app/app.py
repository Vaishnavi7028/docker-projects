from flask import Flask
import mysql.connector

app = Flask(__name__)

@app.route('/')
def home():
    db = mysql.connector.connect(
        host="db",
        user="root",
        password="root",
        database="testdb"
    )
    return "Flask app successfully connected to MySQL 🎉"

if __name__ == '__main__':
    app.run(host='0.0.0.0')