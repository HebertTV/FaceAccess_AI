# FaceAccess AI 🔐

## Descripción

FaceAccess AI es una aplicación de visión por computadora
que permite registrar usuarios e iniciar sesión mediante
verificación facial utilizando redes neuronales
previamente entrenadas.

El proyecto fue desarrollado como parte de la Ingeniería
en Inteligencia Artificial de Hybridge.

## Funcionalidades

- Registro de usuarios mediante fotografías o cámara web.
- Verificación facial con DeepFace.
- Validación de imágenes y detección de rostros.
- Inicio y cierre de sesión.
- Almacenamiento persistente mediante SQLite.
- Historial de intentos de acceso.
- Dashboard de actividad del usuario.

## Tecnologías utilizadas

| Tecnología | Propósito |
|---|---|
| Python | Lógica de programación |
| DeepFace | Verificación facial |
| FaceNet512 | Modelo neuronal preentrenado |
| OpenCV | Procesamiento de imágenes |
| Streamlit | Interfaz gráfica |
| SQLite | Base de datos |
| Pandas | Análisis de registros |
| NumPy | Manipulación de imágenes |

## Arquitectura

El proyecto utiliza una arquitectura modular que separa
la interfaz gráfica, la lógica de verificación facial
y la gestión de la base de datos.

- app.py: interfaz gráfica.
- facial_recognition.py: procesamiento y verificación facial.
- database.py: persistencia y consultas SQL.
- test_verification.py: prueba del modelo neuronal.
- test_database.py: prueba de integración con SQLite.
- requirements.txt: dependencias del proyecto.

## Instalación

Clonar el repositorio:

```bash
git clone URL_DEL_REPOSITORIO
cd FaceAccess_AI
```

Crear un entorno virtual:

```bash
python -m venv .venv
```

Activar el entorno virtual en Windows con Git Bash:

```bash
source .venv/Scripts/activate
```

Para Linux o macOS:

```bash
source .venv/bin/activate
```

Instalar las dependencias:

```bash
python -m pip install -r requirements.txt
```

## Ejecución

```bash
python -m streamlit run app.py --server.address 127.0.0.1
```

Abrir la aplicación en:

http://127.0.0.1:8501

Durante la primera verificación, DeepFace descargará
automáticamente los pesos del modelo neuronal.
Se requiere conexión a Internet para esta descarga.

## Uso

1. Seleccionar la opción Registrarse.
2. Introducir un nombre de usuario.
3. Capturar o cargar una fotografía.
4. Aceptar el consentimiento y registrar el usuario.
5. Iniciar sesión mediante una segunda captura facial.
6. Consultar el historial de accesos.

## Funcionamiento del modelo

FaceNet512 transforma los rostros en vectores numéricos
denominados embeddings.

La aplicación utiliza la distancia coseno para determinar
la similitud entre dos representaciones faciales y decide
si existe una coincidencia según el umbral del modelo.

## Pruebas adicionales

Para ejecutar los archivos de prueba independientes,
crear localmente las siguientes rutas con fotografías
propias, autorizadas o sintéticas:

- data/test/foto1.jpg
- data/test/foto2.jpg

```bash
python test_verification.py
python test_database.py
```

## Privacidad y limitaciones

Las fotografías y los registros se almacenan localmente
y están excluidos del repositorio mediante .gitignore.

Este proyecto es un prototipo académico. No incorpora
controles de seguridad biométrica de producción,
cifrado de fotografías ni detección de suplantación.

## Autor

Hebert Toledo

Estudiante de Ingeniería en Inteligencia Artificial
| Hybridge