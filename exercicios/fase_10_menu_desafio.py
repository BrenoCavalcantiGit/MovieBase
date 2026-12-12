def menu_conversor():
    while True:
        print("1. Converter minutos")
        print("0. Sair")
        opcao = input("Escolha: ")
        if opcao == "1":
            minutos = int(input("Minutos: "))
            horas = minutos // 60
            minutos_restantes = minutos % 60
            print(f"{horas}h {minutos_restantes}min")
        elif opcao == "0":
            break
        else:
            print("Opção inválida")
if __name__ == "__main__":
    menu_conversor()