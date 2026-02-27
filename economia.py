população = 50000

ações = [
    {"nome": "Desligar luzes", "participação": 0.4, "energia": 0.3,
     "agua": 0},
    {"nome": "Banho curto", "participação": 0, 35, "energia": 0, 1, "água"
: 15},
{"nome": "LED nas escolas", "participação": 0.1, "energia": 2.5,
 "água": 0},
{"nome": "Reaproveitar água da chuva", "participação": 0.05, "energia"
: 0, "agua": 100},
{"nome": "Consertar vazamentos", "participação": 0.2, "energia": 0,
 "agua": 80}
]

energia_total = 0
água_total = 0

while True:
    print(" \n Ações disponíveis:")
    for i, a in enumerate(acoes, 1):
        print(f" {i} . {a['nome']} ")
    print("0. Sair")

escolha = input("Escolha uma ação: ")
if escolha == "0":
    break
try:
    acao = acoes[int(escolha) - 1]
except (ValueError, IndexError):
    print("Opção inválida.")
    continue

participantes = int(populacao * acao["participação"])
energia = participantes * acao["energia"]
água = participantes * acao["água"]

energia_total += energia
água_total += água

print(f" \n {acao['nome']} :")
print(f"Participantes: {participantes} ")
print(f"Energia economizada: {energia : .2f } kWh")
print(f"Água economizada: {água : .2f } litros")

print(f" \n Total economizado:")
print(f"Energia: {energia_total : .2f } kWh")
print(f"Água: {água_total : .2f } litros")
print("Fim do programa.")

