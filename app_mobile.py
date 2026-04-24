import flet as ft
import json, os
from datetime import datetime

ARQUIVO = "dados.json"

def carregar():
    if os.path.exists(ARQUIVO):
        return json.load(open(ARQUIVO))
    return []

def salvar(dados):
    json.dump(dados, open(ARQUIVO, "w"), indent=2)

def main(page: ft.Page):
    page.title = "Mari Sesti Doces"

    nome = ft.TextField(label="Cliente")
    pedido = ft.TextField(label="Pedido")
    valor = ft.TextField(label="Valor")

    lista = ft.Column()

    def add(e):
        dados = carregar()
        dados.append({
            "nome": nome.value,
            "pedido": pedido.value,
            "valor": float(valor.value),
            "status": "Novo",
            "hora": datetime.now().strftime("%H:%M")
        })
        salvar(dados)
        nome.value = pedido.value = valor.value = ""
        atualizar()

    def atualizar():
        lista.controls.clear()
        for i, d in enumerate(carregar()):
            lista.controls.append(
                ft.Column([
                    ft.Text(d["nome"]),
                    ft.Text(d["pedido"]),
                    ft.Text(f"R$ {d['valor']}"),
                    ft.Text(d["status"]),
                ])
            )
        page.update()

    page.add(
        nome,
        pedido,
        valor,
        ft.ElevatedButton("Salvar", on_click=add),
        lista
    )

    atualizar()

ft.app(target=main, view=ft.AppView.WEB_BROWSER, port=8550)