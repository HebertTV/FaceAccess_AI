import streamlit as st
import cv2
import numpy as np
import pandas as pd
import tempfile

from pathlib import Path
from uuid import uuid4

from facial_recognition import (
    verify_face,
    validate_image
)

from database import (
    BASE_DIR,
    initialize_database,
    create_user,
    get_user,
    record_access,
    get_access_logs
)


# Configuración de la aplicación

st.set_page_config(
    page_title="FaceAccess AI",
    page_icon="🔐",
    layout="centered"
)

initialize_database()

USERS_DIR = BASE_DIR / "data" / "users"
USERS_DIR.mkdir(parents=True, exist_ok=True)


# Captura de imágenes

def get_photo(key):

    source = st.radio(
        "Origen de la imagen",
        ["Cámara", "Archivo de prueba"],
        horizontal=True,
        key=f"{key}_source"
    )

    if source == "Cámara":

        return st.camera_input(
            "Captura tu rostro",
            key=f"{key}_camera"
        )

    return st.file_uploader(
        "Selecciona una fotografía",
        type=["jpg", "jpeg", "png"],
        key=f"{key}_file"
    )


# Almacenamiento de imágenes

def save_photo(uploaded_file, destination):

    image_bytes = np.frombuffer(
        uploaded_file.getvalue(),
        dtype=np.uint8
    )

    image = cv2.imdecode(
        image_bytes,
        cv2.IMREAD_COLOR
    )

    if image is None:
        raise ValueError("Imagen inválida.")

    if not cv2.imwrite(str(destination), image):
        raise IOError("No se pudo guardar la imagen.")


# Pantalla de registro

def register_page():

    st.header("Crear una cuenta")

    username = st.text_input(
        "Nombre de usuario",
        key="register_username"
    ).strip()

    photo = get_photo("register")

    consent = st.checkbox(
        "Acepto el almacenamiento local de mi fotografía "
        "para esta demostración académica."
    )

    if st.button("Registrarme", type="primary"):

        if not username or photo is None:
            st.warning("Completa todos los campos.")
            return

        if not consent:
            st.warning("Debes aceptar el consentimiento.")
            return

        if get_user(username):
            st.error("Este usuario ya existe.")
            return

        image_path = USERS_DIR / f"{uuid4().hex}.jpg"

        try:

            with st.spinner("Validando rostro..."):

                save_photo(photo, image_path)

                validate_image(image_path)

                create_user(username, str(image_path))

            st.success("Usuario registrado correctamente.")

        except Exception as error:

            image_path.unlink(missing_ok=True)

            st.error(f"Error en el registro: {error}")


# Pantalla de inicio de sesión

def login_page():

    st.header("Inicio de sesión")

    username = st.text_input(
        "Nombre de usuario",
        key="login_username"
    ).strip()

    photo = get_photo("login")

    if st.button("Verificar identidad", type="primary"):

        if not username or photo is None:
            st.warning("Completa todos los campos.")
            return

        user = get_user(username)

        if not user:
            record_access(username, False)
            st.error("Usuario no encontrado.")
            return

        try:

            with st.spinner("Analizando rostro..."):

                with tempfile.TemporaryDirectory() as folder:

                    captured_path = Path(folder) / "capture.jpg"

                    save_photo(photo, captured_path)

                    result = verify_face(
                        user["reference_image"],
                        captured_path
                    )

            record_access(
                username,
                result["verified"],
                result["distance"],
                result["threshold"]
            )

            if result["verified"]:

                st.session_state["authenticated_user"] = (
                    user["username"]
                )

                st.rerun()

            else:

                st.error("Acceso denegado.")
                st.write("Distancia:", result["distance"])
                st.write("Umbral:", result["threshold"])

        except Exception as error:

            record_access(username, False)

            st.error(f"No se pudo verificar: {error}")


# Dashboard del usuario

def dashboard_page():

    username = st.session_state["authenticated_user"]

    st.success("Identidad verificada correctamente.")

    st.header(f"Bienvenido, {username}")

    st.write(
        "Has iniciado sesión mediante verificación facial."
    )

    logs = [
        row for row in get_access_logs()
        if row["username"].casefold() == username.casefold()
    ]

    df = pd.DataFrame(logs)

    if not df.empty:

        col1, col2 = st.columns(2)

        col1.metric(
            "Accesos concedidos",
            int(df["access_granted"].sum())
        )

        col2.metric(
            "Intentos totales",
            len(df)
        )

        st.subheader("Historial de accesos")

        st.dataframe(
            df[[
                "attempted_at",
                "access_granted",
                "distance",
                "threshold"
            ]],
            hide_index=True
        )

    if st.button("Cerrar sesión"):

        del st.session_state["authenticated_user"]

        st.rerun()


# Interfaz principal

st.title("🔐 FaceAccess AI")

st.caption(
    "Sistema de autenticación facial basado en DeepFace"
)

if "authenticated_user" in st.session_state:

    dashboard_page()

else:

    page = st.radio(
        "Selecciona una opción",
        ["Iniciar sesión", "Registrarse"],
        horizontal=True
    )

    if page == "Registrarse":

        register_page()

    else:

        login_page()


# Pie de página

st.divider()

st.caption(
    "Prototipo académico de visión por computadora."
)