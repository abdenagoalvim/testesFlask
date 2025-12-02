from flask import Flask, jsonify, request
from dados import Alunos


app = Flask(__name__)
app.config['JSON_SORT_KEYS'] = False

@app.route('/', methods=['GET'])
def home():
    return jsonify(
        mensagem = 'API de alunos'
    )

@app.route('/alunos', methods=['GET'])
def get_alunos():
    return jsonify(
        mensagem = 'Lista de alunos',
        alunos = Alunos
    )

@app.route('/alunos/<int:matricula>', methods=['GET'])
def get_aluno(matricula):
    for aluno in Alunos:
        if aluno['matricula'] == matricula:
            return jsonify(aluno)

    return jsonify(
        erro = 'Aluno nao encontrado'
    ), 400

@app.route('/alunos', methods=['POST'])
def criar_aluno():
    novo_aluno = request.get_json()
    Alunos.append(novo_aluno)
    return jsonify(
        mensagem = 'Aluno criado com sucesso',
        aluno = novo_aluno
    )

@app.route('/alunos/<int:matricula>', methods=['PUT'])
def editar_aluno(matricula):
    aluno_alterado = request.get_json()
    for indice, aluno in enumerate(Alunos):
        if aluno.get('matricula') == matricula:
            Alunos[indice].update(aluno_alterado)
            return jsonify(
                Alunos[indice]
            )
    return jsonify(erro = 'Aluno nao encontrado'
    ), 400

@app.route('/alunos/<int:matricula>', methods=['DELETE'])
def deletar_aluno(matricula):
    for indice, aluno in enumerate(Alunos):
        if aluno.get('matricula') == matricula:
            del Alunos[indice]
            return jsonify(
                mensagem = 'Aluno deletado com sucesso'
            )
    return jsonify(erro = 'Aluno nao encontrado'
    ), 400



if __name__ == '__main__':
    app.run(debug=True, port=5050)