from hardware import Hardware


class GerenciadorMemoria:
    def __init__(self, hardware):
        self.hardware = hardware

    def alocar(self, quantidade):
        return self.hardware.ram.alocar(quantidade)

    def liberar(self, quantidade):
        self.hardware.ram.liberar(quantidade)


class GerenciadorProcessos:
    def __init__(self, hardware):
        self.hardware = hardware

    def executar_processo(self, processo):
        self.hardware.cpu.executar(processo)


class GerenciadorArquivos:
    def __init__(self, hardware):
        self.hardware = hardware

    def criar_arquivo(self, nome, conteudo):
        self.hardware.hd.salvar(nome, conteudo)

    def ler_arquivo(self, nome):
        return self.hardware.hd.ler(nome)


class Kernel:
    def __init__(self, hardware):
        self.memoria = GerenciadorMemoria(hardware)
        self.processos = GerenciadorProcessos(hardware)
        self.arquivos = GerenciadorArquivos(hardware)
        