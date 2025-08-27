import random

print ("***Jogo do Número Secreto***")

numero_secreto = random.randint (1, 100)

tentativas = 5

while tentativas != 0 and tentativas <= 5:
    numero_escolhido = int(input(f"Digite um número de 1 a 100. Você terá {tentativas} tentativas: \n"))
    if numero_secreto == numero_escolhido:
        print ("Parabéns!!! Você acertou o número")
        break

    if tentativas >= 1 and tentativas <= 5:
        tentativas = tentativas - 1
        
        if tentativas == 0:
            print ("O número secreto era:", numero_secreto)
            print (("Você errou. Gostaria de continuar jogando? \n "))
            tentar_novamente = input ("Sim ou Não? \n")
            tentar_novamente = tentar_novamente.lower()
            
            if tentar_novamente == "sim":
                tentativas = 5
                numero_secreto = random.randint (1, 100)
                continue
            else:
                break
        print ("Você errou. Tente novamente!")
        
        if numero_escolhido > numero_secreto:
            print ("O número secreto é menor que o número escolhido")
        elif numero_escolhido < numero_secreto:
            print ("O número secreto é maior que o número escolhido")
        
        print ("Tentativas retantes: ", tentativas)