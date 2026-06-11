from datetime import datetime

historico = []

ARQUIVO_HISTORICO = "historico.txt"


def registrar_evento(texto):

    horario = datetime.now().strftime("%H:%M:%S")

    evento = f"[{horario}] {texto}"

    historico.append(evento)

    print(f"\n{evento}")

    with open(
        ARQUIVO_HISTORICO,
        "a",
        encoding="utf-8"
    ) as arquivo:

        arquivo.write(evento + "\n")


def mostrar_historico():

    print("\n===== HISTÓRICO =====")

    try:

        with open(
            ARQUIVO_HISTORICO,
            "r",
            encoding="utf-8"
        ) as arquivo:

            conteudo = arquivo.read()

            if not conteudo.strip():

                print("Nenhum evento registrado.")
                return

            print(conteudo)

    except FileNotFoundError:

        print("Nenhum histórico encontrado.")