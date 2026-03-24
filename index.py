print("RODANDO INDEX.PY")
from flask import Flask, request, jsonify
from flask_bcrypt import Bcrypt
import mysql.connector

app = Flask(__name__)
bcrypt = Bcrypt(app)

# conexão com banco
db = mysql.connector.connect(
    host="localhost",
    user="root",
    password="",
    database="sistema_login"
)

cursor = db.cursor()

# 📌 Cadastro
@app.route('/register', methods=['GET','POST'])
def register():

    if request.method == 'GET':
        return '''
        <form method="POST">
            <input name="username" placeholder="Usuário">
            <input name="password" type="password" placeholder="Senha">
            <button type="submit">Cadastrar</button>
        </form>
        '''

    if request.is_json:
        data = request.json
        username = data['username']
        password = data['password']
    else:
        username = request.form['username']
        password = request.form['password']

    hashed = bcrypt.generate_password_hash(password).decode('utf-8')

    try:
        cursor.execute(
            "INSERT INTO usuarios (username, password) VALUES (%s, %s)",
            (username, hashed)
        )
        db.commit()
        return jsonify({"msg": "Usuário registrado!"})
    except:
        return jsonify({"msg": "Usuário já existe!"})


@app.route('/login', methods=['GET', 'POST'])
def login():

    if request.method == 'GET':
        return '''
        <form method="POST">
            <input name="username" placeholder="Usuário">
            <input name="password" type="password" placeholder="Senha">
            <button type="submit">Login</button>
        </form>
        '''

    if request.is_json:
        data = request.json
        username = data['username']
        password = data['password']
    else:
        username = request.form['username']
        password = request.form['password']

    cursor.execute(
        "SELECT password FROM usuarios WHERE username=%s",
        (username,)
    )
    user = cursor.fetchone()

    if user and bcrypt.check_password_hash(user[0], password):
        return jsonify({"msg": "Login bem-sucedido!"})
    else:
        return jsonify({"msg": "Credenciais inválidas!"})


if __name__ == '__main__':
    print("INICIANDO FLASK...")
    app.run(debug=True)