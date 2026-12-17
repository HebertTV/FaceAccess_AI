# FaceAccess AI 🔐

Sistema de verificación facial desarrollado con Python,
DeepFace, Streamlit y SQLite.

## 📌 Descripción

FaceAccess AI es una aplicación de visión por computadora
que permite registrar usuarios e iniciar sesión mediante
verificación facial, utilizando redes neuronales
previamente entrenadas.

Este proyecto fue desarrollado como parte de la Ingeniería
en Inteligencia Artificial de Hybridge.

## 🚀 Funcionalidades

- Registro de usuarios mediante cámara web o fotografías.
- Verificación facial utilizando DeepFace.
- Detección y validación de rostros.
- Inicio y cierre de sesión.
- Almacenamiento de usuarios mediante SQLite.
- Registro de intentos de acceso concedidos y denegados.
- Dashboard con indicadores e historial de actividad.
- Almacenamiento local de fotografías.

## 🛠️ Tecnologías utilizadas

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

## 📂 Estructura del proyecto

```text
FaceAccess_AI/
├── app.py
├── database.py
├── facial_recognition.py
├── test_database.py
├── test_verification.py
├── requirements.txt
├── README.md
└── .gitignore
```

La carpeta `data/` se genera localmente y no se incluye
en el repositorio por motivos de privacidad.

## ⚙️ Instalación

### 1. Clonar el repositorio

```bash
git clone https://github.com/HebertTV/FaceAccess_AI.git
cd FaceAccess_AI
```

### 2. Crear un entorno virtual

```bash
python -m venv .venv
```

### 3. Activar el entorno virtual

Windows con Git Bash:

```bash
source .venv/Scripts/activate
```

Windows con PowerShell:

```powershell
.\.venv\Scripts\Activate.ps1
```

Linux o macOS:

```bash
source .venv/bin/activate
```

### 4. Instalar las dependencias

```bash
python -m pip install --upgrade pip
python -m pip install -r requirements.txt
```

## ▶️ Ejecución

Ejecutar el siguiente comando:

```bash
python -m streamlit run app.py --server.address 127.0.0.1
```

Acceder desde el navegador a:

http://127.0.0.1:8501

Durante la primera verificación facial, DeepFace descargará
automáticamente los pesos del modelo neuronal FaceNet512.
Este proceso requiere una conexión a Internet y puede
tardar algunos minutos.

## 👤 Guía de uso

### Registro

1. Seleccionar la opción Registrarse.
2. Introducir un nombre de usuario.
3. Capturar una fotografía mediante la cámara web
   o cargar una imagen.
4. Aceptar el consentimiento.
5. Presionar Registrarme.

### Inicio de sesión

1. Seleccionar Iniciar sesión.
2. Introducir el nombre de usuario registrado.
3. Capturar o cargar una nueva fotografía.
4. Presionar Verificar identidad.
5. Acceder al dashboard si la verificación es exitosa.

## 🧠 Funcionamiento de la inteligencia artificial

La aplicación utiliza FaceNet512, una red neuronal
preentrenada que transforma las características de
un rostro en un vector numérico de 512 dimensiones,
conocido como embedding.

DeepFace compara los embeddings de la fotografía
registrada y la fotografía capturada utilizando la
distancia coseno.

Si la distancia es igual o inferior al umbral
establecido por el modelo, se acepta la coincidencia.
De lo contrario, se deniega el acceso.

## 🗄️ Base de datos

La aplicación utiliza SQLite para almacenar información
mediante dos tablas principales:

- users: información de los usuarios registrados.
- access_logs: historial de intentos de acceso.

Las consultas SQL utilizan parámetros para reducir
el riesgo de inyección SQL.

## 🧪 Pruebas

La aplicación permite comprobar los siguientes escenarios:

- Registro de usuarios nuevos.
- Prevención de usuarios duplicados.
- Verificación de fotografías del mismo rostro.
- Comparación de rostros diferentes.
- Validación de imágenes sin rostros.
- Consulta del historial de accesos.
- Cierre de sesión.

Para ejecutar las pruebas independientes, colocar dos
fotografías propias, autorizadas o sintéticas en:

```text
data/test/foto1.jpg
data/test/foto2.jpg
```

Ejecutar:

```bash
python test_verification.py
python test_database.py
```

## 🔒 Privacidad y limitaciones

Las fotografías y la base de datos se almacenan
localmente y se excluyen del repositorio mediante
el archivo .gitignore.

FaceAccess AI es un prototipo académico y no debe
utilizarse como sistema de autenticación en producción,
ya que no incorpora cifrado biométrico, detección
de suplantación ni controles avanzados de seguridad.

## 👨‍💻 Autor

**Hebert Toledo**

Estudiante de Ingeniería en Inteligencia Artificial
— Hybridge.

- GitHub: https://github.com/HebertTV
- LinkedIn: https://www.linkedin.com/in/heberttoledo-dataanalyst/

---

Proyecto académico desarrollado para aplicar técnicas
de inteligencia artificial y visión por computadora
en una aplicación funcional.