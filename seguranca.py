from historico import registrar_evento
from estatisticas import carregar, salvar


class SistemaSeguranca:

    def __init__(self):

        self.armado = False
        self.alarme = False

        dados = carregar()

        self.invasoes = dados["invasoes"]
        self.alarmes = dados["alarmes"]

    def armar(self):

        if self.armado:

            print("Sistema já está armado.")
            return

        self.armado = True

        registrar_evento("SISTEMA ARMADO")

    def desarmar(self):

        if not self.armado:

            print("Sistema já está desarmado.")
            return

        self.armado = False
        self.alarme = False

        registrar_evento("SISTEMA DESARMADO")

    def disparar_alarme(self):

        self.alarme = True

        self.alarmes += 1

        dados = carregar()

        dados["alarmes"] = self.alarmes

        salvar(dados)

        registrar_evento("ALARME DISPARADO")

    def registrar_invasao(self):

        self.invasoes += 1

        dados = carregar()

        dados["invasoes"] = self.invasoes

        salvar(dados)

        registrar_evento("MOVIMENTO DETECTADO")