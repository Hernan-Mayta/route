from flask import Flask

app = Flask(__name__)

@app.route("/usuario/<nombre>")
def perfil_usurio(nombre):
    return f"Perfil de: <strong>{nombre}</strong>"

@app.route("/post/<id>")
def ver_post(id):
    return f"Mostrando el post: <strong>{id}</strong>"

@app.route("/categoria/<categoria>/<producto>")
def productos(categoria,producto):
    return f"Categoria: {categoria}, producto: {producto}"    

if __name__ == '__main__':
    app.run(debug = True)