from flask import Flask, render_template


app = Flask(__name__)


@app.route("/")
@app.route("/index")
@app.route("/index.html")
def inicio():
    return render_template("index.html")


@app.route("/sobre")
@app.route("/sobre-nos")
@app.route("/sobre.html")
def sobre():
    return render_template("sobre.html")


@app.route("/servicos")
@app.route("/servicos.html")
@app.route("/servico")
@app.route("/servico.html")
def servicos():
    return render_template("servico.html")


@app.route("/parceiros")
@app.route("/parceiros.html")
def parceiros():
    return render_template("parceiros.html")


if __name__ == "__main__":
    app.run(debug=True)
