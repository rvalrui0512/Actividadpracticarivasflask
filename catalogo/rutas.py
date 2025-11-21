from flask import Blueprint, render_template

catalogo_bp=Blueprint('catalogo', __name__)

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

@catalogo_bp.route('/catalogo')
def catalogo():
    return render_template(
        'catalogo.html',
        instrumentos=instrumentos
    )

@catalogo_bp.route('/item/<int:id>')
def detalle(id):
    for instrumento in instrumentos:
        if instrumento["id"] == id:
            return render_template(
                'item.html', 
                instrumento=instrumento
            )

if __name__ == '__main__':
    catalogo_bp.run(debug=True)