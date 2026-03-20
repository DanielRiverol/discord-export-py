import flet as ft
import requests
import csv
import os

TOKEN = "TU_TOKEN"


def main(page: ft.Page):
    # --- Configuración de la Ventana ---
    page.title = "Exportador de Discord"
    page.window.width = 450
    page.window.height = 550
    page.theme_mode = ft.ThemeMode.DARK  # Modo oscuro elegante
    page.vertical_alignment = ft.MainAxisAlignment.CENTER
    page.horizontal_alignment = ft.CrossAxisAlignment.CENTER
    page.window.resizable = False  # Para que no deformen la app

    # --- Elementos de la Interfaz ---
    titulo = ft.Text("🚀 Exportador de Miembros", size=24, weight=ft.FontWeight.BOLD)
    # CORRECCIÓN: ft.Colors en mayúscula
    subtitulo = ft.Text(
        "Descarga la lista de miembros en CSV", color=ft.Colors.GREY_400
    )

    server_id_input = ft.TextField(
        label="ID del Servidor (Guild ID)",
        width=300,
        text_align=ft.TextAlign.CENTER,
        border_color=ft.Colors.BLUE_400,
    )

    status_text = ft.Text("", size=14, text_align=ft.TextAlign.CENTER)
    progress_ring = ft.ProgressRing(
        visible=False
    )  # Ruedita de carga oculta por defecto

    # --- Lógica de la API ---
    def obtener_roles(guild_id):
        url = f"https://discord.com/api/v10/guilds/{guild_id}/roles"
        headers = {"Authorization": f"Bot {TOKEN}"}
        res = requests.get(url, headers=headers)
        if res.status_code == 200:
            return {rol["id"]: rol["name"] for rol in res.json()}
        return {}

    # --- Acción del Botón ---
    def exportar_click(e):
        guild_id = server_id_input.value.strip()

        if not guild_id:
            status_text.value = "❌ Por favor, ingresa un ID válido."
            status_text.color = ft.Colors.RED_400
            page.update()
            return

        # Bloqueamos la UI mientras carga
        status_text.value = "⏳ Conectando con Discord..."
        status_text.color = ft.Colors.BLUE_200
        progress_ring.visible = True
        export_btn.disabled = True
        page.update()

        try:
            roles_map = obtener_roles(guild_id)
            headers = {"Authorization": f"Bot {TOKEN}"}
            miembros = []
            last_id = 0

            while True:
                url = f"https://discord.com/api/v10/guilds/{guild_id}/members?limit=1000&after={last_id}"
                res = requests.get(url, headers=headers)

                if res.status_code != 200:
                    status_text.value = (
                        f"❌ ERROR {res.status_code}: Verifica el ID o los permisos."
                    )
                    status_text.color = ft.Colors.RED_400
                    progress_ring.visible = False
                    export_btn.disabled = False
                    page.update()
                    return

                data = res.json()
                if not data:
                    break

                miembros.extend(data)
                last_id = data[-1]["user"]["id"]

            # Guardado nativo en Descargas
            carpeta_descargas = os.path.join(os.path.expanduser("~"), "Downloads")
            nombre_archivo = f"Reporte_Miembros_{guild_id}.csv"
            ruta_completa = os.path.join(carpeta_descargas, nombre_archivo)

            with open(
                ruta_completa, mode="w", newline="", encoding="utf-8-sig"
            ) as file:
                writer = csv.writer(file)
                writer.writerow(
                    ["Username", "Global Name", "UserID", "Nickname", "Roles"]
                )

                for m in miembros:
                    user = m.get("user", {})
                    username = user.get("username", "")
                    global_name = user.get("global_name", "") or "N/A"
                    user_id = user.get("id", "")
                    nickname = m.get("nick", "") or "N/A"

                    nombres_roles = [
                        roles_map.get(rid, rid) for rid in m.get("roles", [])
                    ]
                    roles_str = ", ".join(nombres_roles)

                    writer.writerow(
                        [username, global_name, user_id, nickname, roles_str]
                    )

            # Mostramos éxito
            status_text.value = f"✅ ¡Éxito! {len(miembros)} miembros exportados.\nRevisa tus Descargas."
            status_text.color = ft.Colors.GREEN_400

        except Exception as ex:
            status_text.value = "❌ Ocurrió un error de conexión."
            status_text.color = ft.Colors.RED_400

        finally:
            # Restauramos la UI
            progress_ring.visible = False
            export_btn.disabled = False
            page.update()

    export_btn = ft.Button(
        content="Exportar a CSV",  # <-- Flet 0.80 usa 'content' en lugar de 'text'
        icon=ft.Icons.DOWNLOAD,
        on_click=exportar_click,
        width=200,
        height=50,
        color=ft.Colors.WHITE,
        bgcolor=ft.Colors.BLUE_700,
    )

    # --- Agregamos todo a la pantalla ---
    page.add(
        titulo,
        subtitulo,
        ft.Container(height=30),  # Espaciador invisible
        server_id_input,
        ft.Container(height=10),
        export_btn,
        ft.Container(height=20),
        progress_ring,
        status_text,
    )


# CORRECCIÓN: La nueva forma de lanzar la app en Flet 0.80+
ft.run(main)
