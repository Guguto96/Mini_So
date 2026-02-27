class CPU:
    def executar(self, processo):
        print(f"[CPU] Executando processo: {processo.nome}")


class RAM:
    def __init__(self, tamanho):
        self.tamanho = tamanho
        self.memoria_usada = 0

    def alocar(self, quantidade):
        if self.memoria_usada + quantidade <= self.tamanho:
            self.memoria_usada += quantidade
            print(f"[RAM] Alocado {quantidade}MB")
            return True
        else:
            print("[RAM] Memória insuficiente!")
            return False

    def liberar(self, quantidade):
        self.memoria_usada -= quantidade
        print(f"[RAM] Liberado {quantidade}MB")


class HD:
    def __init__(self):
        self.arquivos = {}

    def salvar(self, nome, conteudo):
        self.arquivos[nome] = conteudo
        print(f"[HD] Arquivo '{nome}' salvo.")

    def ler(self, nome):
        return self.arquivos.get(nome, "Arquivo não encontrado")


class Hardware:
    def __init__(self):
        self.cpu = CPU()
        self.ram = RAM(1024)
        self.hd = HD()