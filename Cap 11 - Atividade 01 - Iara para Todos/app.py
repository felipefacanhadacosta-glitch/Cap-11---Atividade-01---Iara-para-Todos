from flask import Flask, render_template, request, jsonify
import json, os

app = Flask(__name__)

USER_FILE = 'users.json'

@app.route('/')
def index():
    return render_template('index.html')

@app.route('/cadastro', methods=['POST'])
def cadastro():
    nome = request.form.get('nome')
    email = request.form.get('email')
    senha = request.form.get('senha')

    novo_usuario = {"nome": nome, "email": email, "senha": senha}

    if not os.path.exists(USER_FILE):
        with open(USER_FILE, 'w') as f:
            json.dump([], f)

    with open(USER_FILE, 'r') as f:
        usuarios = json.load(f)

    usuarios.append(novo_usuario)

    with open(USER_FILE, 'w') as f:
        json.dump(usuarios, f, indent=4, ensure_ascii=False)

    return jsonify({"message": "Cadastro realizado com sucesso!"})

if __name__ == '__main__':
    app.run(debug=True)
