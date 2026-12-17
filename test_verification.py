from facial_recognition import verify_face

try:

    result = verify_face(
        "data/test/foto1.jpg",
        "data/test/foto2.jpg"
    )

    print("Verificación:", result["verified"])
    print("Distancia:", result["distance"])
    print("Umbral:", result["threshold"])

    if result["verified"]:
        print("Acceso concedido")
    else:
        print("Acceso denegado")

except Exception as error:
    print(f"Error: {error}")