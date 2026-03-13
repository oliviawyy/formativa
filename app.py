from flask import Flask, render_template, request, redirect
import mysql.connector
from model.select import recuperar_descricao, salvar_descricao, excluir_descricao, mudar_requisitos

app = Flask(__name__)


@app.route("/")
def pagina_principal():

    return render_template("index.html")

@app.route("/requisitos")
def pagina_requisitos():
    requisitos = recuperar_descricao()

    return render_template("requisitos.html", requisitos = requisitos)

@app.route("/descricao/post", methods=["POST"])
def api_inseir_requisito():

    nome_descricao = request.form.get("descricao")
    nome_nivel = request.form.get("nivel")
    nome_valor = request.form.get("valor")

    if salvar_descricao( nome_descricao, nome_nivel, nome_valor):

        return redirect("/requisitos")
    else:
        return "Erro ao adicionar"
    
@app.route("/requisitos/delete/<codigo>")
def deletar_registros(codigo):
    excluir_descricao(codigo)
    return redirect("/requisitos")


@app.route("/requisitos/ativar/<codigo>/<status>")
def mudar_status_requisitos (codigo, status):
    mudar_requisitos(codigo, status)
    return redirect("/requisitos")

if __name__ == "__main__":
    app.run(debug=True)