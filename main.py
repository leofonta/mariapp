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
    page.theme_mode = ft.ThemeMode.LIGHT
    page.bgcolor = "#f5f5f5"

    # CAMPOS
    nome = ft.TextField(label="Cliente")
    pedido = ft.TextField(label="Pedido")
    valor = ft.TextField(label="Valor (R$)")

    lista = ft.Column(scroll=ft.ScrollMode.ALWAYS, expand=True)

    # -------- ADICIONAR --------
    def adicionar(e):
        if not nome.value or not valor.value:
            return

        dados = carregar()

        dados.append({
            "nome": nome.value,
            "pedido": pedido.value,
            "valor": float(valor.value),
            "status": "Novo",
            "hora": datetime.now().strftime("%H:%M")
        })

        salvar(dados)

        nome.value = ""
        pedido.value = ""
        valor.value = ""

        atualizar()

    # -------- MUDAR STATUS --------
    def mudar_status(i):
        dados = carregar()

        ordem = ["Novo", "Preparando", "Saiu", "Entregue"]
        atual = dados[i]["status"]

        dados[i]["status"] = ordem[(ordem.index(atual) + 1) % 4]

        salvar(dados)
        atualizar()

    # -------- DELETAR --------
    def deletar(i):
        dados = carregar()
        dados.pop(i)
        salvar(dados)
        atualizar()

    # -------- ATUALIZAR LISTA --------
    def atualizar():
        lista.controls.clear()

        for i, d in enumerate(carregar()):

            cor = {
                "Novo": "#2196F3",
                "Preparando": "#FF9800",
                "Saiu": "#9C27B0",
                "Entregue": "#4CAF50"
            }[d["status"]]

            lista.controls.append(
                ft.Container(
                    content=ft.Column([
                        ft.Row([
                            ft.Text(d["nome"], weight="bold"),
                            ft.Container(
                                content=ft.Text(d["status"], color="white"),
                                bgcolor=cor,
                                padding=5,
                                border_radius=20
                            )
                        ], alignment="spaceBetween"),

                        ft.Text(d["pedido"]),

                        ft.Row([
                            ft.Text(f"R$ {d['valor']:.2f}", weight="bold"),
                            ft.Text(d["hora"], size=12)
                        ], alignment="spaceBetween"),

                        ft.Row([
                            ft.ElevatedButton(
                                "Avançar",
                                on_click=lambda e, i=i: mudar_status(i)
                            ),
                            ft.IconButton(
                                icon=ft.Icons.DELETE,
                                on_click=lambda e, i=i: deletar(i)
                            )
                        ])
                    ]),
                    bgcolor="white",
                    padding=15,
                    border_radius=15,
                    shadow=ft.BoxShadow(blur_radius=8, color="#00000022")
                )
            )

        page.update()

    # -------- UI --------
    page.add(
        ft.Column([
            ft.Text("🍰 Mari Sesti Doces", size=25, weight="bold"),

            nome,
            pedido,
            valor,

            ft.ElevatedButton("Adicionar Pedido", on_click=adicionar),

            ft.Divider(),

            lista
        ], expand=True)
    )

    atualizar()


# WEB
ft.run(
    main,
    view=ft.AppView.WEB_BROWSER,
    port=8550,
    host="0.0.0.0"
)