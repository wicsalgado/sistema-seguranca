import tkinter as tk
from tkinter import messagebox, simpledialog
from config import *
from monitoramento import Monitoramento
from seguranca import SistemaSeguranca
from historico import historico
from estatisticas import carregar
import serial

# Conexão com Arduino
arduino = serial.Serial(PORTA_ARDUINO, 9600, timeout=1)

# Sistema e monitoramento
sistema = SistemaSeguranca()
monitor = Monitoramento()
monitor.iniciar(arduino, sistema)

# Variável para contador de tentativas de login
tentativas_login = 0
max_tentativas = 3

# Função de login
def login():
    global tentativas_login
    while tentativas_login < max_tentativas:
        senha = simpledialog.askstring("Login", "Digite a senha:", show="*")
        if senha == SENHA_PADRAO:
            messagebox.showinfo("Sucesso", "Senha correta! Bem-vindo.")
            return True
        else:
            tentativas_login += 1
            messagebox.showerror("Erro", f"Senha incorreta! ({tentativas_login}/{max_tentativas})")
    # Se chegou aqui, 3 tentativas erradas
    sistema.disparar_alarme()
    arduino.write(b"ALARME\n")
    messagebox.showerror("ALARME", "3 tentativas incorretas!\nALARME DISPARADO!")
    return False

# Criar a janela principal
janela = tk.Tk()
janela.title("Sistema de Segurança")
janela.geometry("500x450")

# Título
titulo = tk.Label(janela, text="CASA INTELIGENTE", font=("Arial", 18, "bold"))
titulo.pack(pady=20)

# Labels indicadores
status_label = tk.Label(janela, text="Status: DESARMADO", font=("Arial", 12))
status_label.pack(pady=5)

temp_label = tk.Label(janela, text="Temperatura: -- °C", font=("Arial", 12))
temp_label.pack()

ldr_label = tk.Label(janela, text="Luminosidade: --", font=("Arial", 12))
ldr_label.pack()

mov_label = tk.Label(janela, text="Movimento: NÃO", font=("Arial", 12))
mov_label.pack()

alarme_label = tk.Label(janela, text="Alarme: INATIVO", font=("Arial", 12))
alarme_label.pack(pady=10)

# Funções dos botões
def armar():
    senha = simpledialog.askstring("Senha", "Digite a senha para ARMAR:", show="*")
    if senha != SENHA_PADRAO:
        messagebox.showerror("Erro", "Senha incorreta!")
        return
    if sistema.armado:
        messagebox.showinfo("Aviso", "Sistema já está armado.")
        return
    sistema.armar()
    arduino.write(b"ARMAR\n")

def desarmar():
    senha = simpledialog.askstring("Senha", "Digite a senha para DESARMAR:", show="*")
    if senha != SENHA_PADRAO:
        messagebox.showerror("Erro", "Senha incorreta!")
        return
    if not sistema.armado:
        messagebox.showinfo("Aviso", "Sistema já está desarmado.")
        return
    sistema.desarmar()
    arduino.write(b"DESARMAR\n")

def abrir_historico():
    janela_hist = tk.Toplevel()
    janela_hist.title("Histórico")
    janela_hist.geometry("500x300")
    texto = tk.Text(janela_hist)
    texto.pack(fill="both", expand=True)
    try:
        with open("historico.txt", "r", encoding="utf-8") as arquivo:
            texto.insert("1.0", arquivo.read())
    except:
        texto.insert("1.0", "Nenhum histórico encontrado.")

def abrir_estatisticas():
    dados = carregar()
    janela_est = tk.Toplevel()
    janela_est.title("Estatísticas")
    janela_est.geometry("300x200")
    tk.Label(janela_est, text=f"Invasões: {dados['invasoes']}").pack(pady=10)
    tk.Label(janela_est, text=f"Alarmes: {dados['alarmes']}").pack(pady=10)
    tk.Label(janela_est, text=f"Inicializações: {dados['inicializacoes']}").pack(pady=10)

# Frame de botões principais
frame_botoes = tk.Frame(janela)
frame_botoes.pack(pady=20)

btn_armar = tk.Button(frame_botoes, text="ARMAR", width=15, command=armar)
btn_armar.grid(row=0, column=0, padx=10)

btn_desarmar = tk.Button(frame_botoes, text="DESARMAR", width=15, command=desarmar)
btn_desarmar.grid(row=0, column=1, padx=10)

btn_hist = tk.Button(janela, text="HISTÓRICO", width=20, command=abrir_historico)
btn_hist.pack(pady=5)

btn_est = tk.Button(janela, text="ESTATÍSTICAS", width=20, command=abrir_estatisticas)
btn_est.pack(pady=5)

# Função para atualizar indicadores a cada 1 segundo
def atualizar_labels():

    global alarme_alertado

    temp_label.config(text=f"Temperatura: {monitor.temperatura} °C")
    ldr_label.config(text=f"Luminosidade: {monitor.ldr}")
    mov_label.config(text=f"Movimento: {'SIM' if monitor.movimento == '1' else 'NÃO'}")
    alarme_label.config(text=f"Alarme: {'ATIVO' if sistema.alarme else 'INATIVO'}")
    status_label.config(text=f"Status: {'🟢 ARMADO' if sistema.armado else '🔴 DESARMADO'}")

    # 🔥 AQUI ESTÁ A CORREÇÃO
    if sistema.alarme and not alarme_alertado:
        alarme_alertado = True
        messagebox.showwarning(
            "ALARME",
            "⚠ MOVIMENTO DETECTADO!\nALARME DISPARADO!"
        )

    # Reset quando sistema for desarmado
    if not sistema.armado:
        alarme_alertado = False

    janela.after(1000, atualizar_labels)

# Tela de login antes de abrir a central
if login():
    atualizar_labels()
    janela.mainloop()