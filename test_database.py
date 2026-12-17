from database import (
    initialize_database,
    create_user,
    get_user,
    record_access,
    get_access_logs
)

from facial_recognition import verify_face

initialize_database()

if not get_user("demo"):
    create_user("demo", "data/test/foto1.jpg")

user = get_user("demo")

result = verify_face(
    user["reference_image"],
    "data/test/foto2.jpg"
)

record_access(
    username="demo",
    granted=result["verified"],
    distance=result["distance"],
    threshold=result["threshold"]
)

print("Usuario:", user)
print("Historial:", get_access_logs())