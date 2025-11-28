import os

# Nombre del proyecto
project_name = "tutorial_app"

# Estructura de carpetas
folders = [
    project_name,
    f"{project_name}/images",
    f"{project_name}/css",
    f"{project_name}/js"
]

# Archivos base
files = {
    f"{project_name}/index.html": "",
    f"{project_name}/css/style.css": "",
    f"{project_name}/js/script.js": "",
    f"{project_name}/version.txt": "v1.0.0 - Proyecto iniciado\n"
}

# Crear carpetas
for folder in folders:
    os.makedirs(folder, exist_ok=True)

# Crear archivos
for path, content in files.items():
    with open(path, "w", encoding="utf-8") as f:
        f.write(content)

print("Estructura creada con éxito.")