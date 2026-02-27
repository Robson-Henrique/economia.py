populacao = 50000

acoes = [
    {"nome": "Desligar luzes", "participacao": 0.4, "energia": 0.3, "agua": 0},
    {"nome": "Banho curto", "participacao": 0.35, "energia": 0.1, "agua": 15},
    {"nome": "LED nas escolas", "participacao": 0.1, "energia": 2.5, "agua": 0},
    {"nome": "Reaproveitar água da chuva", "participacao": 0.05, "energia": 0, "agua": 100},
    {"nome": "Consertar vazamentos", "participacao": 0.2, "energia": 0, "agua": 80}
]

energia_total = 0
agua_total = 0

while True:
    print("\nAções disponíveis:")
    for i, a in enumerate(acoes, 1):
        print(f"{i}. {a['nome']}")
    print("0. Sair")

    escolha = input("Escolha uma ação: ")
    if escolha == "0":
        break
    try:
        acao = acoes[int(escolha) - 1]
    except (ValueError, IndexError):
        print("Opção inválida.")
        continue

    participantes = int(populacao * acao["participacao"])
    energia = participantes * acao["energia"]
    agua = participantes * acao["agua"]

    energia_total += energia
    agua_total += agua

    print(f"\n{acao['nome']}:")
    print(f"Participantes: {participantes}")
    print(f"Energia economizada: {energia:.2f} kWh")
    print(f"Água economizada: {agua:.2f} litros")

print(f"\nTotal economizado:")
print(f"Energia: {energia_total:.2f} kWh")
print(f"Água: {agua_total:.2f} litros")
print("Fim do programa.")

