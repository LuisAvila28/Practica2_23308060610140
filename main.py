import flet as ft

def main(page: ft.Page):
    page.title = "Registro de Eventos"
    page.padding = 30
    page.scroll = "auto"

    # ---------- TÍTULO ----------
    titulo = ft.Text(
        value="Formulario de Registro de Eventos",
        size=28,
        weight=ft.FontWeight.BOLD
    )

    # ---------- CONTROLES ----------
    nombre_evento = ft.TextField(
        label="Nombre del evento",
        hint_text="Ej: Congreso de Tecnología 2026"
    )

    tipo_evento = ft.Dropdown(
        label="Tipo de evento",
        options=[
            ft.dropdown.Option("Conferencia"),
            ft.dropdown.Option("Taller"),
            ft.dropdown.Option("Reunión"),
        ],
        value="Conferencia"
    )

    modalidad = ft.RadioGroup(
        content=ft.Row([
            ft.Radio(value="Presencial", label="Presencial"),
            ft.Radio(value="Virtual", label="Virtual"),
        ]),
        value="Presencial"
    )

    inscripcion = ft.Checkbox(
        label="¿Requiere inscripción previa?",
        value=False
    )

    duracion = ft.Slider(
        min=1,
        max=8,
        divisions=7,
        label="{value} horas",
        value=1
    )

    mensaje_error = ft.Text(
        value="",
        size=14,
        weight=ft.FontWeight.BOLD,
        color=ft.Colors.RED
    )

    resumen = ft.Text(
        value="",
        size=16,
        weight=ft.FontWeight.W_500,
        color=ft.Colors.BLUE
    )

    # ---------- FUNCIÓN BOTÓN ----------
    def mostrar_resumen(e):
        if nombre_evento.value.strip() == "":
            mensaje_error.value = "⚠️ El nombre del evento no puede estar vacío."
            resumen.value = ""
        else:
            mensaje_error.value = ""
            resumen.value = (
                f"📌 Nombre: {nombre_evento.value}\n"
                f"📂 Tipo: {tipo_evento.value}\n"
                f"🖥 Modalidad: {modalidad.value}\n"
                f"📝 Requiere inscripción: {'Sí' if inscripcion.value else 'No'}\n"
                f"⏳ Duración: {int(duracion.value)} horas"
            )
        page.update()

    # ---------- BOTÓN (VERSIÓN MODERNA FLET) ----------
    boton = ft.ElevatedButton(
        content=ft.Text("Mostrar resumen", color=ft.Colors.WHITE),
        on_click=mostrar_resumen,
        style=ft.ButtonStyle(
            bgcolor=ft.Colors.BLUE
        )
    )

    # ---------- DISEÑO ----------
    page.add(
        ft.Column(
            [
                titulo,
                nombre_evento,
                tipo_evento,
                ft.Text("Modalidad"),
                modalidad,
                inscripcion,
                ft.Text("Duración estimada (horas)"),
                duracion,
                boton,
                mensaje_error,
                ft.Divider(),
                resumen
            ],
            spacing=15
        )
    )

ft.app(target=main)