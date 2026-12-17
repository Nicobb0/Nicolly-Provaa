from flask import Flask, render_template, request

from dados import oficinas
from processamento import filtrar_oficinas, validar_grupo


app = Flask(__name__)


@app.route("/", methods=["GET", "POST"])
def consultar():
    if request.method == "GET":
        return render_template("oficinas.html")

    texto = request.form.get("pessoas", "")
    grupo,erro = validar_grupo(texto)

    if erro is not None:
        return render_template("oficinas.html", resultado=None, erro=erro)

    resultado= filtrar_oficinas(oficinas,grupo)
    return render_template("oficinas.html", resultado=resultado, erro=None)


if __name__ == "__main__":
    app.run()
