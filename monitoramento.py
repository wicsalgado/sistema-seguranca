import threading


class Monitoramento:

    def __init__(self):

        self.temperatura = "N/A"
        self.ldr = "N/A"
        self.movimento = "0"

    def iniciar(self, arduino, sistema):

        def monitorar():

            while True:

                try:

                    linha = (
                        arduino.readline()
                        .decode()
                        .strip()
                    )

                    if not linha.startswith("TEMP="):
                        continue

                    partes = linha.split(";")

                    self.temperatura = (
                        partes[0].split("=")[1]
                    )

                    self.ldr = (
                        partes[1].split("=")[1]
                    )

                    self.movimento = (
                        partes[2].split("=")[1]
                    )

                    if (
                        sistema.armado
                        and self.movimento == "1"
                        and not sistema.alarme
                    ):

                        sistema.registrar_invasao()

                        arduino.write(
                            b"ALARME\n"
                        )

                        sistema.disparar_alarme()

                except:
                    pass

        thread = threading.Thread(
            target=monitorar,
            daemon=True
        )

        thread.start()