saldo = 0.0
extrato = ""

def adicionarDinheiro(valor):
    global saldo
    global extrato
    
    if valor > 0:
        saldo += valor
        extrato += f"Depósito: R$ {valor:.2f}\n"
        print(f"Depósito realizado com sucesso! Saldo atual: R$ {saldo:.2f}")
    
    else:
        print("Operação falhou! O valor informado é inválido.")

def SacarDinheiro(valor_saque):
    global saldo
    global extrato
    
    if valor_saque <= 0:
        print("Operação falhou! O valor informado é inválido.")
    
    elif valor_saque > saldo:
        print("Saldo insuficiente para realizar o saque.")
    
    else:
        saldo -= valor_saque
        extrato += f"Saque: R$ {valor_saque:.2f}\n"
        print(f"Saque realizado com sucesso! Saldo atual: R$ {saldo:.2f}")

def MostrarExtrato():
    print("\n================ EXTRATO ================")
    print("Não foram realizadas movimentações." if not extrato else extrato)
    print(f"Saldo atual: R$ {saldo:.2f}")
    print("==========================================")

opcao = None
while opcao != '0':
    print("\n================ MENU ================")
    print("1 - Adicionar Dinheiro")
    print("2 - Sacar Dinheiro")
    print("3 - Mostrar Extrato")
    print("0 - Sair")
    print("======================================")
    
    opcao = input("Opção desejada: ")

    if opcao == '1':
        print("\nADICIONAR DINHEIRO ======================")
        valor = float(input("Informe o valor do depósito: "))
        adicionarDinheiro(valor)

    elif opcao == '2':
        print("\nSACAR DINHEIRO ==========================")
        valor = float(input("Informe o valor do saque: "))
        SacarDinheiro(valor)

    elif opcao == '3':
        MostrarExtrato()

    elif opcao == '0':
        print("Sistema encerrado. Até logo!")
        
    else:
        print("Opção inválida! Tente novamente.")