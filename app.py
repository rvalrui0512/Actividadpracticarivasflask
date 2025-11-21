from flask import Flask, render_template, url_for
from catalogo.rutas import catalogo_bp

app = Flask(__name__)
app.register_blueprint(catalogo_bp)

instrumentos = [
    {"id": 1, "nombre": "Guitarra Flamenca", "precio": 200, "imagen": "guitarra.png"},
    {"id": 2, "nombre": "Violín", "precio": 350, "imagen": "violin.png"},
    {"id": 3, "nombre": "Batería", "precio": 500, "imagen": "bateria.png"},
    {"id": 4, "nombre": "Piano", "precio": 800, "imagen": "piano.png"},
    {"id": 5, "nombre": "Corneta", "precio": 150, "imagen": "corneta.png"},
    {"id": 6, "nombre": "Saxofón", "precio": 600, "imagen": "saxofon.png"},
    {"id": 7, "nombre": "Trompeta", "precio": 250, "imagen": "trompeta.png"},
    {"id": 8, "nombre": "Flauta Traversa", "precio": 300, "imagen": "flautatravesera.png"},
    {"id": 9, "nombre": "Bajo Eléctrico", "precio": 450, "imagen": "bajoelectrico.png"},
    {"id": 10, "nombre": "Ukelele", "precio": 120, "imagen": "ukelele.png"}
]

@app.route('/')
def inicio():
    titulo="Listado de Productos"
    mensaje="Bienvenido a la tienda de instrumentos musicales"
    return render_template(
        'index.html', 
        titulo=titulo, 
        mensaje=mensaje, 
        instrumentos=instrumentos
    )

# @app.route('/catalogo')
# def catalogo():
#     return render_template(
#         'catalogo.html',
#         instrumentos=instrumentos
#     )

# @app.route('/item/<int:id>')
# def detalle(id):
#     for instrumento in instrumentos:
#         if instrumento["id"] == id:
#             return render_template(
#                 'item.html', 
#                 instrumento=instrumento
#             )

if __name__ == '__main__':
    app.run(debug=True)
