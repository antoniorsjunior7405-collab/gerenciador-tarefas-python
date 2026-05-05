import os
import sys

tarefas = []


def caminho_do_arquivo(nome_arquivo):
    if getattr(sys, "frozen", False):
        pasta_base = os.path.dirname(sys.executable)
    else:
        pasta_base = os.path.dirname(os.path.abspath(__file__))

    return os.path.join(pasta_base, nome_arquivo)


def gerar_html(tarefas, caminho_html):
    html = """
<!DOCTYPE html>
<html lang="pt-br">
<head>
    <meta charset="UTF-8">
    <title>Lista de Tarefas</title>
    <style>
        body {
            font-family: Arial, sans-serif;
            margin: 40px;
            background-color: #f4f4f4;
        }

        h1 {
            text-align: center;
        }

        .tarefa {
            background-color: white;
            padding: 15px;
            margin-bottom: 15px;
            border-radius: 8px;
        }

        ul {
            margin-top: 10px;
        }
    </style>
</head>
<body>
    <h1>Lista de Tarefas</h1>
"""

    if len(tarefas) == 0:
        html += "<p>Nenhuma tarefa cadastrada.</p>"
    else:
        for tarefa in tarefas:
            html += f"""
    <div class="tarefa">
        <h2>{tarefa["nome"]}</h2>
        <ul>
"""

            if len(tarefa["detalhes"]) == 0:
                html += "<li>Sem detalhes adicionados.</li>"
            else:
                for detalhe in tarefa["detalhes"]:
                    html += f"<li>{detalhe}</li>"

            html += """
        </ul>
    </div>
"""

    html += """
</body>
</html>
"""

    with open(caminho_html, "w", encoding="utf-8") as arquivo:
        arquivo.write(html)


while True:
    print("\n1 - Adicionar tarefa")
    print("2 - Listar tarefas")
    print("3 - Adicionar detalhes")
    print("4 - Sair e gerar HTML")

    opcao = input("Escolha: ").strip()

    if opcao == "1":
        nome = input("Digite sua tarefa: ").strip().upper()

        tarefas.append({
            "nome": nome,
            "detalhes": []
        })

        print("Tarefa adicionada!")

    elif opcao == "2":
        if len(tarefas) == 0:
            print("Nenhuma tarefa")
        else:
            for indice, tarefa in enumerate(tarefas):
                print(f"{indice + 1} - {tarefa['nome']}")

                for detalhe in tarefa["detalhes"]:
                    print(f"   - {detalhe}")

    elif opcao == "3":
        if len(tarefas) == 0:
            print("Nenhuma tarefa para detalhar.")
        else:
            busca = input("Qual tarefa deseja detalhar? ").strip().upper()

            encontrou = False

            for tarefa in tarefas:
                if tarefa["nome"] == busca:
                    encontrou = True

                    detalhe = input("Digite um detalhe: ").strip()
                    tarefa["detalhes"].append(detalhe)

                    print("Detalhe adicionado!")

            if not encontrou:
                print("Tarefa não encontrada.")

    elif opcao == "4":
        caminho_html = caminho_do_arquivo("tarefas.html")

        gerar_html(tarefas, caminho_html)

        print("Arquivo HTML gerado com sucesso!")
        print("Local:", caminho_html)

        os.startfile(caminho_html)

        input("Pressione Enter para sair...")
        break

    else:
        print("Opção inválida.")