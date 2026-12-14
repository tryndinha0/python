from flask import Flask, jsonify

app = Flask(__name__)

# Esta variável irá simular o contador do Delphi.
# Em uma aplicação real, a API deveria receber o contador do Delphi
# ou ter um banco de dados para armazenar os cadastros.
# Para este exemplo, vamos simplificar.
contador_cadastros = 0

@app.route('/cadastrar')
def cadastrar_nome():
    """Endpoint para simular um cadastro e verificar o alarme."""
    global contador_cadastros
    
    # Simula o incremento do contador de cadastros
    contador_cadastros += 1

    # Lógica do alarme
    if contador_cadastros >= 5:
        # Retorna uma mensagem de alarme
        return jsonify({
            "status": "sucesso",
            "mensagem": "Atenção: 5 nomes cadastrados!",
            "alarme": True
        })
    else:
        # Retorna uma mensagem normal
        return jsonify({
            "status": "sucesso",
            "mensagem": f"Cadastro número {contador_cadastros} realizado.",
            "alarme": False
        })

@app.route('/reset')
def resetar_contador():
    """Endpoint para resetar o contador, útil para testes."""
    global contador_cadastros
    contador_cadastros = 0
    return jsonify({
        "status": "sucesso",
        "mensagem": "Contador resetado para 0."
    })

if __name__ == '__main__':
    # Roda a API no localhost, na porta 5000.
    app.run(port=5000)