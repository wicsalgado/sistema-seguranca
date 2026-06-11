import json
import os

ARQUIVO = "estatisticas.json"


def carregar():

    if not os.path.exists(ARQUIVO):

        return {
            "invasoes": 0,
            "alarmes": 0,
            "inicializacoes": 0
        }

    with open(
        ARQUIVO,
        "r",
        encoding="utf-8"
    ) as arquivo:

        return json.load(arquivo)


def salvar(dados):

    with open(
        ARQUIVO,
        "w",
        encoding="utf-8"
    ) as arquivo:

        json.dump(
            dados,
            arquivo,
            indent=4
        )