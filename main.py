import flet as ft

def main(page: ft.Page):
    page.title = "Meu Primeiro app Flet"
    page.bgcolor = "#c570fa"
    # bgcolor colori a pagina inteira
    page.vertical_alignment = ft.MainAxisAlignment.CENTER
    page.horizontal_alignment = ft.CrossAxisAlignment.CENTER 
    page.add(
        ft.Text(value="Evellyn 😍🫶 "),
        ft.ElevatedButton("Clique Aqui")
    )

ft.run(main)