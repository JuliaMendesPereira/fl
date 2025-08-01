import flet as ft


# numero=int(input("qual o numero"))
# começo=int(input("aonde começo"))
# fim=int(input("aonde acaba"))
def main(page: ft.Page):
    numero = ft.TextField(hint_text="Qual o numero :")
    comeco = ft.TextField(hint_text="Qual o numero do começo :")
    fim = ft.TextField(hint_text="Qual o numero do fim:")

    def Adicionar_numero():
        ...
    botao_adicionar = ft.ElevatedButton("Adicionar numero", on_click=Adicionar_numero)
    page.add(ft.Row([numero],alignment="center"),ft.Row([comeco],alignment="center"),ft.Row([fim],alignment="center"),ft.Row([botao_adicionar]))















ft.app(target=main)


# while começo <=fim:
#     print(f"{começo} x {numero} = {começo*numero}")
#     começo+=1