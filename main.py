from hardware import Hardware
from kernel import Kernel
from api import API
from interface import InterfaceGrafica


def main():
    hardware = Hardware()
    kernel = Kernel(hardware)
    api = API(kernel)

    interface = InterfaceGrafica(api, hardware)
    interface.executar()


if __name__ == "__main__":
    main()