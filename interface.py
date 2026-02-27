import tkinter as tk
from tkinter import messagebox
from tkinter import ttk
from app import Processo


class InterfaceGrafica:
    def __init__(self, api, hardware):
        self.api = api
        self.hardware = hardware

        self.janela = tk.Tk()
        self.janela.title("Mini Sistema Operacional")
        self.janela.geometry("700x500")
        self.janela.resizable(False, False)

        # ====== TÍTULO ======
        titulo = tk.Label(
            self.janela,
            text="Mini Sistema Operacional",
            font=("Arial", 18, "bold"),
        )
        titulo.pack(pady=10)

        # ====== FRAME PRINCIPAL ======
        frame_principal = tk.Frame(self.janela)
        frame_principal.pack(pady=10)

        # ==============================
        # FRAME PROCESSOS
        # ==============================
        frame_proc = ttk.LabelFrame(frame_principal, text="Gerenciamento de Processos")
        frame_proc.grid(row=0, column=0, padx=15, pady=10)

        tk.Label(frame_proc, text="Nome do Processo:").grid(row=0, column=0, padx=5, pady=5)
        self.entry_nome = tk.Entry(frame_proc, width=20)
        self.entry_nome.grid(row=0, column=1, padx=5)

        tk.Label(frame_proc, text="Memória (MB):").grid(row=1, column=0, padx=5, pady=5)
        self.entry_memoria = tk.Entry(frame_proc, width=20)
        self.entry_memoria.grid(row=1, column=1, padx=5)

        tk.Button(
            frame_proc,
            text="Executar Processo",
            width=20,
            command=self.criar_processo,
        ).grid(row=2, column=0, columnspan=2, pady=10)

        # ==============================
        # FRAME ARQUIVOS
        # ==============================
        frame_arq = ttk.LabelFrame(frame_principal, text="Sistema de Arquivos")
        frame_arq.grid(row=0, column=1, padx=15, pady=10)

        tk.Label(frame_arq, text="Nome do Arquivo:").grid(row=0, column=0, padx=5, pady=5)
        self.entry_arquivo = tk.Entry(frame_arq, width=20)
        self.entry_arquivo.grid(row=0, column=1, padx=5)

        tk.Label(frame_arq, text="Conteúdo:").grid(row=1, column=0, padx=5, pady=5)
        self.entry_conteudo = tk.Entry(frame_arq, width=20)
        self.entry_conteudo.grid(row=1, column=1, padx=5)

        tk.Button(
            frame_arq,
            text="Salvar Arquivo",
            width=20,
            command=self.salvar_arquivo,
        ).grid(row=2, column=0, columnspan=2, pady=5)

        tk.Button(
            frame_arq,
            text="Ler Arquivo",
            width=20,
            command=self.ler_arquivo,
        ).grid(row=3, column=0, columnspan=2, pady=5)

        # ==============================
        # STATUS DO SISTEMA
        # ==============================
        frame_status = ttk.LabelFrame(self.janela, text="Status do Sistema")
        frame_status.pack(fill="x", padx=20, pady=10)

        self.label_memoria = tk.Label(
            frame_status,
            text=self.status_memoria(),
            font=("Arial", 10, "bold"),
        )
        self.label_memoria.pack(pady=5)

        # ==============================
        # LOG DO SISTEMA
        # ==============================
        frame_log = ttk.LabelFrame(self.janela, text="Log do Sistema")
        frame_log.pack(fill="both", expand=True, padx=20, pady=10)

        self.text_log = tk.Text(frame_log, height=8)
        self.text_log.pack(fill="both", expand=True)

      # ==============================
    # FUNÇÕES
    # ==============================

    def status_memoria(self):
        usada = self.hardware.ram.memoria_usada
        total = self.hardware.ram.tamanho
        return f"Uso de Memória: {usada}MB / {total}MB"

    def atualizar_status(self):
        self.label_memoria.config(text=self.status_memoria())

    def log(self, mensagem):
        self.text_log.insert(tk.END, mensagem + "\n")
        self.text_log.see(tk.END)

    def criar_processo(self):
        try:
            nome = self.entry_nome.get()
            memoria = int(self.entry_memoria.get())

            processo = Processo(nome, memoria)

            sucesso = self.api.criar_processo(processo)

            if sucesso:
                self.log(f"Processo '{nome}' executando ({memoria}MB)")
                self.atualizar_status()

                self.janela.after(
                    3000,
                    lambda p=processo: self.finalizar_processo(p)
                )

            else:
                messagebox.showerror(
                    "Erro de Memória",
                    "Memória insuficiente para executar o processo!"
                )

        except ValueError:
            messagebox.showerror("Erro", "Digite um número válido para memória.")

    def finalizar_processo(self, processo):
        self.api.finalizar_processo(processo)
        self.log(f"Processo '{processo.nome}' finalizado")
        self.atualizar_status()

    def salvar_arquivo(self):
        nome = self.entry_arquivo.get()
        conteudo = self.entry_conteudo.get()

        self.api.salvar_arquivo(nome, conteudo)
        self.log(f"Arquivo '{nome}' salvo")

    def ler_arquivo(self):
        nome = self.entry_arquivo.get()
        conteudo = self.api.ler_arquivo(nome)

        self.log(f"Arquivo '{nome}' lido")
        messagebox.showinfo("Conteúdo do Arquivo", conteudo)

    def executar(self):
        self.janela.mainloop()