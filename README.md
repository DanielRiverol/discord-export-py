````markdown
# 🚀 Exportador de Miembros de Discord (GUI Flet)

Aplicación de escritorio multiplataforma (Windows/macOS) para exportar la lista completa de miembros de un servidor de Discord (Guild) a un archivo CSV.  
Los archivos se guardan automáticamente en la carpeta de **Descargas** del usuario.

Desarrollada con **Python** y **Flet** (interfaz gráfica basada en Flutter).

---

## 📋 Requisitos Previos

1. **Python 3.8+**
2. **Token de Bot de Discord** válido
3. Bot invitado al servidor con **Server Members Intent** activado en el  
   https://discord.com/developers/applications

---

## 🛠️ Instalación y Configuración Local

### 1. Clonar el repositorio y preparar el entorno

```bash
# Clonar el repositorio
git clone <URL_DE_TU_REPOSITORIO>
cd <NOMBRE_DE_LA_CARPETA>

# Crear entorno virtual

# Windows
python -m venv entorno_bot
entorno_bot\Scripts\activate

# macOS / Linux
python3 -m venv entorno_bot
source entorno_bot/bin/activate
````

---

### 2. Instalar dependencias

```bash
pip install -r requirements.txt
```

---

### 3. Configurar el Token

Abrí `export.py` y reemplazá:

```python
TOKEN = "TU_TOKEN_REAL_AQUI"
```

⚠️ **Nunca subas tu token real a GitHub**

---

### 4. Ejecutar la aplicación (modo prueba)

```bash
python export.py
```

---

## 📦 Compilar la aplicación (Ejecutable)

Usamos **PyInstaller** para generar un ejecutable standalone.

⚠️ Debes compilar en el mismo sistema operativo donde se va a usar:

* Windows → `.exe`
* macOS → `.app` / binario Unix

---

### 🍎 macOS

```bash
pyinstaller --clean --noconsole --onefile --icon=icono.png --collect-all flet export.py
```

---

### 🪟 Windows

(Asegurate de tener `icono.ico` en la carpeta)

```bash
pyinstaller --clean --noconsole --onefile --icon=icono.ico --collect-all flet export.py
```

---

## 🚀 Resultado

El ejecutable final se genera en:

```
dist/
```

Listo para distribuir sin necesidad de instalar Python.

