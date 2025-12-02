import sqlite3
from flask import Flask, jsonify, request

def get_db_connection():
    conn = sqlite3.connect('banco2.db')
    conn.row_factory = sqlite3.Row
    return conn


app = Flask(__name__)

app.config['JSON_SORT_KEYS'] = False

@app.route('/', methods=['GET'])
def home():
    return jsonify(mensagem='API de alunos'), 200

@app.route('/alunos', methods=['GET'])
def get_alunos():
    # conn = sqlite3.connect('banco.db')
    # conn.row_factory = sqlite3.Row
    conn = get_db_connection()
    cursor = conn.cursor()
    alunos = cursor.execute("SELECT * FROM alunos").fetchall()
    conn.close()

    alunos_lst = [dict(row) for row in alunos]
    # alunos_lst = [{'mat': row[0], 'nome': row[1], 'nota': row[2]} for row in alunos]
    return jsonify(alunos_lst), 200

@app.route('/alunos/<int:matricula>', methods=['GET'])
def get_aluno(matricula):
    conn = get_db_connection()
    cursor = conn.cursor()
    aluno = cursor.execute("SELECT * FROM alunos WHERE matricula = ?", (matricula,)).fetchone()
    conn.close()

    if aluno is None:
        return jsonify(erro='Aluno nao encontrado'), 400
    
    aluno_dict = dict(aluno)
    return jsonify(aluno_dict), 200

@app.route('/alunos', methods=['POST'])
def criar_aluno():
    novo_aluno = request.get_json()
    conn = get_db_connection()
    cursor = conn.cursor()
    cursor.execute("INSERT INTO alunos (matricula, nome, nota) VALUES (?, ?, ?)", 
                   (novo_aluno['matricula'], novo_aluno['nome'], novo_aluno['nota']))
    conn.commit()
    conn.close
    return jsonify(
        mensagem= 'Aluno criado com sucesso',
        aluno=novo_aluno
    ), 201

@app.route('/alunos/<int:matricula>', methods=['PUT'])
def editar_aluno(matricula):
    aluno_alterado = request.get_json()
    conn = get_db_connection()
    cursor = conn.cursor()
    cursor.execute("UPDATE alunos SET nome = ?, nota = ? WHERE matricula = ?", 
                   (aluno_alterado['nome'], aluno_alterado['nota'], matricula))
    conn.commit()
    conn.close
    return jsonify(
        mensagem='Aluno alterado com sucesso',
        aluno=aluno_alterado
    ), 200

@app.route('/alunos/<int:matricula>', methods=['DELETE'])
def deletar_aluno(matricula):
    conn = get_db_connection()
    cursor = conn.cursor()
    cursor.execute("DELETE FROM alunos WHERE matricula = ?", (matricula,))
    conn.commit()
    conn.close
    return jsonify(
        mensagem='Aluno deletado com sucesso'
    ), 200
    
if __name__ == '__main__':
    app.run(debug=True, port=5000)
