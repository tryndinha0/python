from flask import Flask, request, jsonify 

app = Flask(__name__)


produtos = [
    {
        'id': 1,
        'nome': 'produto1',
        'qtd': 3,
        'descricao': 'descricao1'
    },
    {
        'id': 2,
        'nome': 'produto2',
        'qtd': 1,
        'descricao': 'descricao2'
    },
    {
        'id': 3,
        'nome': 'produto3',
        'qtd': 31,
        'descricao': 'descricao3'
    },
    {
        'id': 4,
        'nome': 'produto4',
        'qtd': 2,
        'descricao': 'descricao4'
    }
]



@app.route('/', methods=['GET'])
def pegar_produtos():
    return jsonify(produtos)

@app.route('/produtos/<int:id>', methods=['GET'])
def pegar_produtos_por_id(id):
    for produto in produtos:
        if produto.get('id') == id:
            return jsonify(produto)

@app.route('/produtos/<int:id>',methods=["PUT"])
def atualizar_produto(id):
    produto_atualizacao = request.get_json()
    
    
    for produto in produtos:
        if produto.get('id') == id:
            produto.update(produto_atualizacao)
            return jsonify(produto)

@app.route('/produtos', methods=['POST'])
def criar_produtos():
    produto_novo = request.get_json()
    produto_novo['id'] = len(produtos) + 1
    produtos.append(produto_novo)
    return jsonify(produto_novo), 201

@app.route('/produtos/<int:id>', methods=['DELETE'])
def deletar_produto(id):
   global produtos
   produto_removido = [produto for produto in produtos if produto['id']==id]
   
   if not produto_removido:
       return jsonify({'erro': 'prduto nao encontrado'}), 404
   
   
   produtos = [produto for produto in produtos if produto['id']!=id]
   
   return jsonify({'mensagem': 'produto deletado com suceso'}), 200
    
app.run(debug = True)