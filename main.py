import time

VERMELHO = "\033[91m"
AMARELO = "\033[93m"
VERDE = "\033[92m"
APAGADO = "\033[90m"
RESET = "\033[0m"

tempo_verde = 5
tempo_amarelo = 2
tempo_vermelho = 5

def desenhar_semaforo(cor_atual):

    if cor_atual == "vermelho":
        bola_v = VERMELHO + "●" + RESET
    else:
        bola_v = APAGADO + "○" + RESET

    if cor_atual == "amarelo":
        bola_a = AMARELO + "●" + RESET
    else:
        bola_a = APAGADO + "○" + RESET

    if cor_atual == "verde":
        bola_g = VERDE + "●" + RESET
    else:
        bola_g = APAGADO + "○" + RESET

    print("       ┌─────┐")
    print(f"       │  {bola_v}  │")
    print(f"       │  {bola_a}  │")
    print(f"       │  {bola_g}  │")
    print("       └──┬──┘")
    print("          │")
    print("       ═══╧═══")

def mensagem_da_cor(cor):
    if cor == "vermelho":
        return "PARE", "Pedestres podem atravessar"
    elif cor == "amarelo":
        return "ATENÇÃO", "Reduza a velocidade"
    else:
        return "SIGA", "Pedestres aguardam"

def mostrar_fase(cor, segundos, ciclo_atual, total_ciclos):
    for s in range(segundos, 0, -1):
        print("\033[H\033[J", end="")

        msg_principal, msg_extra = mensagem_da_cor(cor)

        print("==========================================")
        print(f"     SEMÁFORO INTELIGENTE - Ciclo {ciclo_atual}/{total_ciclos}")
        print("==========================================\n")

        desenhar_semaforo(cor)

        print(f"\n        >> {msg_principal} <<")
        print(f"        {msg_extra}")
        print(f"\n        Mudando em: {s} segundo(s)")
        print("\n==========================================")

        time.sleep(1)

def simular_semaforo():
    print("\n--- Simulação do Semáforo ---")
    num_ciclos = int(input("Quantos ciclos completos você quer simular? "))

    if num_ciclos <= 0:
        print("Número inválido de ciclos.")
        return

    print("\nIniciando simulação em 2 segundos...")
    time.sleep(2)

    for ciclo in range(1, num_ciclos + 1):
        mostrar_fase("verde", tempo_verde, ciclo, num_ciclos)
        mostrar_fase("amarelo", tempo_amarelo, ciclo, num_ciclos)
        mostrar_fase("vermelho", tempo_vermelho, ciclo, num_ciclos)

    print("\n\nSimulação encerrada com sucesso!")
    print(f"Total de ciclos completos: {num_ciclos}")

def configurar_tempos():
    global tempo_verde, tempo_amarelo, tempo_vermelho

    print("\n--- Configurar Tempos ---")
    print(f"Tempo atual VERDE:    {tempo_verde}s")
    print(f"Tempo atual AMARELO:  {tempo_amarelo}s")
    print(f"Tempo atual VERMELHO: {tempo_vermelho}s")
    print()

    novo_verde = int(input("Novo tempo VERDE (segundos): "))
    novo_amarelo = int(input("Novo tempo AMARELO (segundos): "))
    novo_vermelho = int(input("Novo tempo VERMELHO (segundos): "))

    if novo_verde < 1 or novo_amarelo < 1 or novo_vermelho < 1:
        print("Os tempos precisam ser maiores que zero. Configuração cancelada.")
        return

    tempo_verde = novo_verde
    tempo_amarelo = novo_amarelo
    tempo_vermelho = novo_vermelho

    print("Tempos atualizados com sucesso!")

def modo_pedestre():
    """Aciona uma travessia rápida de pedestre (vermelho por mais tempo)."""
    print("\n--- Modo Pedestre Ativado ---")
    print("Botão de travessia pressionado!")
    time.sleep(1)

    mostrar_fase("amarelo", 2, 1, 1)
    mostrar_fase("vermelho", 8, 1, 1) 

    print("\nTravessia concluída. Voltando ao fluxo normal.")


def menu():
    print("\n========================================")
    print("       SISTEMA DE SEMÁFORO")
    print("========================================")
    print("1 - Iniciar simulação")
    print("2 - Configurar tempos")
    print("3 - Acionar modo pedestre")
    print("0 - Sair")
    print("========================================")

print("Bem-vindo(a) ao Sistema de Semáforo!")

opcao = -1
while opcao != 0:
    menu()
    opcao = int(input("Escolha uma opção: "))

    if opcao == 1:
        simular_semaforo()
    elif opcao == 2:
        configurar_tempos()
    elif opcao == 3:
        modo_pedestre()
    elif opcao == 0:
        print("\nEncerrando o sistema. Até logo!")
    else:
        print("Opção inválida.")
