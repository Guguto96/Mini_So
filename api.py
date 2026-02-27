class API:
    def __init__(self, kernel):
        self.kernel = kernel

    def criar_processo(self, processo):
        if self.kernel.memoria.alocar(processo.memoria):
            self.kernel.processos.executar_processo(processo)
            return True
        else:
            return False

    def finalizar_processo(self, processo):
        self.kernel.memoria.liberar(processo.memoria)

    def salvar_arquivo(self, nome, conteudo):
        self.kernel.arquivos.criar_arquivo(nome, conteudo)

    def ler_arquivo(self, nome):
        return self.kernel.arquivos.ler_arquivo(nome)