import random
import time 
import sys

naipes = "♥♦♠♣"
extras = "JQKA"

baralho = []

def monta_baralho():
    for i in range(2, 11):
        for naipe in naipes:
            baralho.append(str(i)+naipe)


    for extra in extras:
        for naipe in naipes:
            baralho.append(extra+naipe)


monta_baralho()
#print(baralho)

def verifica_pontos(carta):
    if len(carta) == 3:
        num = 10
    elif carta[0].isdigit():
        num = int(carta[0])
    elif carta[0] == "A":
        num = 11
    else:
        num = 10
    return num

contador = 0
pontos_jogador = 0


while True:
    num = random.randint(0, len(baralho)-1)

    carta = baralho.pop(num)

    contador += 1
    print(f"Sua {contador} Carta é: {carta}")
    time.sleep(2)

    pontos_jogador += verifica_pontos(carta)

    if pontos_jogador >= 21:
        break

    if contador >= 2:
        outra = input("Outra Carta (S/N)? ").upper()
        if outra == "N":
         break

print()
print("="*40)
print(f"=> Total de Pontos do Jogador: {pontos_jogador}")
print("="*40)
print()

if pontos_jogador > 21:
        print("Bah... Voce perdeu. Tente outra vez 😔")
        sys.exit()

                ##########################################################################JOGADA DO COMPUTADOR#################################################################################################

contador = 0
pontos_pc = 0


while True:
    num = random.randint(0, len(baralho)-1)

    carta = baralho.pop(num)

    contador += 1
    print(f"A {contador} Carta do computador é: {carta}")
    time.sleep(2)

    pontos_pc += verifica_pontos(carta)

    if pontos_pc > pontos_jogador or pontos_pc > 21:
        break

print()
print("="*40)
print(f"=> Total de Pontos do PC: {pontos_pc}")
print("="*40)
print()

if pontos_pc > 21:
        print("Parabens, Voce Venceu!")
elif pontos_pc == pontos_jogador:
        print("Xi... Deu Empate!")
else: 
        print("Voce perdeu!")