from colorama import Fore, Style, init
init(autoreset=True)

situacoes = ["Muito baixo (critico)", "Baixo", "Médio", "Alto", "Muito alto (alerta)"]

def obter_cor_nivel(nivel):
    if nivel == 1:
        return Fore.RED
    elif nivel == 2:
        return Fore.YELLOW
    elif nivel == 3:
        return Fore.GREEN
    elif nivel == 4:
        return Fore.CYAN
    elif nivel == 5:
        return Fore.BLUE

def exibir_status(nivel):
    indice = nivel - 1
    cor = obter_cor_nivel(nivel)
    texto = situacoes[indice]
    print(f"Status do Reservatório: {cor}{texto}")

print("--- MONITORAMENTO DE RESERVATÓRIO ---")
exibir_status(1)
exibir_status(2)
exibir_status(3)
exibir_status(4)
exibir_status(5)