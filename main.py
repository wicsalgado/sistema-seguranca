import serial

from config import *
from historico import mostrar_historico
from seguranca import SistemaSeguranca
from monitoramento import Monitoramento
from estatisticas import carregar, salvar


arduino = serial.Serial(
    PORTA_ARDUINO,
    9600,
    timeout=1
)

# Atualiza contador de inicializações

dados = carregar()

dados["inicializacoes"] += 1

salvar(dados)

# Cria sistema e monitoramento

sistema = SistemaSeguranca()

monitor = Monitoramento()

monitor.iniciar(
    arduino,
    sistema
)

# Login inicial

tentativas = 0

while True:

    senha = input("Digite a senha: ")

    if senha == SENHA_PADRAO:

        sistema.armar()

        arduino.write(
            b"ARMAR\n"
        )

        break

    tentativas += 1

    print(
        f"Senha incorreta ({tentativas}/3)"
    )

    if tentativas >= 3:

        sistema.disparar_alarme()

        arduino.write(
            b"ALARME\n"
        )

        print(
            "\n🚨 ALARME DISPARADO 🚨"
        )

        exit()

# Menu principal

while True:

    print(
        "\n===== CENTRAL DE SEGURANÇA ====="
    )

    print(
        f"Status: "
        f"{'ARMADO' if sistema.armado else 'DESARMADO'}"
    )

    print("\n1 - Armar sistema")
    print("2 - Desarmar sistema")
    print("3 - Ver status atual")
    print("4 - Ver histórico")
    print("5 - Ver estatísticas")
    print("6 - Sair")

    opcao = input("\nEscolha: ")

    # ARMAR

    if opcao == "1":

        if sistema.armado:

            print(
                "\nSistema já está armado."
            )

        else:

            sistema.armar()

            arduino.write(
                b"ARMAR\n"
            )

    # DESARMAR

    elif opcao == "2":

        if not sistema.armado:

            print(
                "\nSistema já está desarmado."
            )

        else:

            senha = input(
                "Digite a senha: "
            )

            if senha == SENHA_PADRAO:

                sistema.desarmar()

                arduino.write(
                    b"DESARMAR\n"
                )

            else:

                print(
                    "\nSenha incorreta."
                )


    elif opcao == "3":

        print(
            "\n===== STATUS ====="
        )

        print(
            f"Sistema: "
            f"{'ARMADO' if sistema.armado else 'DESARMADO'}"
        )

        print(
            f"Temperatura: "
            f"{monitor.temperatura}°C"
        )

        print(
            f"LDR: "
            f"{monitor.ldr}"
        )

        print(
            f"Movimento: "
            f"{'SIM' if monitor.movimento == '1' else 'NÃO'}"
        )

        print(
            f"Alarme: "
            f"{'ATIVO' if sistema.alarme else 'INATIVO'}"
        )


    elif opcao == "4":

        mostrar_historico()


    elif opcao == "5":

        dados = carregar()

        print(
            "\n===== ESTATÍSTICAS ====="
        )

        print(
            f"Invasões detectadas: "
            f"{dados['invasoes']}"
        )

        print(
            f"Alarmes disparados: "
            f"{dados['alarmes']}"
        )

        print(
            f"Inicializações do sistema: "
            f"{dados['inicializacoes']}"
        )


    elif opcao == "6":

        arduino.write(
            b"DESARMAR\n"
        )

        print(
            "\nEncerrando sistema..."
        )

        break

    else:

        print(
            "\nOpção inválida."
        )