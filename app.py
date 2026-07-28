from flask import Flask, jsonify, request

app = Flask(__name__)

productos = [
    {
        "id": 1,
        "nombre": "Coca-Cola",
        "precio": 8.00,
        "stock": 20
    },
    {
        "id": 2,
        "nombre": "Galletas",
        "precio": 5.50,
        "stock": 15
    }
]


@app.route("/", methods=["GET"])
def inicio():
    return jsonify({
        "mensaje": "Bienvenido a la API de Productos"
    })


@app.route("/productos", methods=["GET"])
def obtener_productos():
    return jsonify(productos)


@app.route("/productos/<int:id_producto>", methods=["GET"])
def obtener_producto(id_producto):

    for producto in productos:
        if producto["id"] == id_producto:
            return jsonify(producto)

    return jsonify({
        "mensaje": "Producto no encontrado"
    }), 404


@app.route("/productos", methods=["POST"])
def agregar_producto():

    datos = request.get_json()

    if datos is None:
        return jsonify({
            "mensaje": "Debe enviar datos en formato JSON"
        }), 400

    if (
        "nombre" not in datos
        or "precio" not in datos
        or "stock" not in datos
    ):
        return jsonify({
            "mensaje": "Debe enviar nombre, precio y stock"
        }), 400

    nuevo_id = max(
        [producto["id"] for producto in productos],
        default=0
    ) + 1

    nuevo_producto = {
        "id": nuevo_id,
        "nombre": datos["nombre"],
        "precio": datos["precio"],
        "stock": datos["stock"]
    }

    productos.append(nuevo_producto)

    return jsonify({
        "mensaje": "Producto agregado correctamente",
        "producto": nuevo_producto
    }), 201


@app.route("/productos/<int:id_producto>", methods=["PUT"])
def actualizar_producto(id_producto):

    datos = request.get_json()

    if datos is None:
        return jsonify({
            "mensaje": "Debe enviar datos en formato JSON"
        }), 400

    for producto in productos:
        if producto["id"] == id_producto:

            producto["nombre"] = datos.get(
                "nombre",
                producto["nombre"]
            )

            producto["precio"] = datos.get(
                "precio",
                producto["precio"]
            )

            producto["stock"] = datos.get(
                "stock",
                producto["stock"]
            )

            return jsonify({
                "mensaje": "Producto actualizado correctamente",
                "producto": producto
            })

    return jsonify({
        "mensaje": "Producto no encontrado"
    }), 404


@app.route("/productos/<int:id_producto>", methods=["DELETE"])
def eliminar_producto(id_producto):

    for producto in productos:
        if producto["id"] == id_producto:
            productos.remove(producto)

            return jsonify({
                "mensaje": "Producto eliminado correctamente"
            })

    return jsonify({
        "mensaje": "Producto no encontrado"
    }), 404


if __name__ == "__main__":
    app.run(debug=True)