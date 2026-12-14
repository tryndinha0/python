from flask import Flask, jsonify, request

app = Flask(__name__)


livros =[
    {
        'id':1,
        'título': 'livro 1',
        'autor': 'Autor 2'
    },
    {
        'id':2,
        'título': 'livro 2',
        'autor': 'Autor 2'    
    },
    {
        'id':2,
        'título': 'livro 3',
        'autor': 'Autor 3'
    },
]

@app.route('/livros', methods=['GET'])
def obterLivros():
    return jsonify(livros)

@app.route('/livros/<int:id>', methods=['GET'])
def obter_livro_por_id(id):
    for livro in livros:
        if livro.get('id') == id:
            return jsonify(livro)

@app.route('/livors/<int:id>', methods=['PUT'])
def editar_livro_por_id(id):
    livro_alterado = request.get_json()
    for indice,livro in enumerate(livros):
        if livro.get('id') == id:
            livros[indice].update(livro_alterado)

@app.route('/livros',methods=['POST'])
def incluir_novo_livro():
    novo_livro = request.json()
    livros.append(novo_livro)

@app.route('/livros/<int:id>',methods=['DELETE'])
def excluir_livro(id):
    for indice, livro in enumerate(livros):
        if livro.get('id') == id:
            del livros[indice]
    
app.run(port=5000,host='localhost',debug=True)
