#Cinema
from os import scandir


nome = input("Digite seu nome: ")
sobrenome = input("Digite seu sobrenome: ") 
print("Olá, " + nome + " " + sobrenome + "! Seja bem-vindo(a) ao cinema!")
print("Aqui estão os filmes disponíveis para você assistir:")
print(" filme the mario")
print("filme do Backrooms")
print("filme do Jurassic Park ")
filme = input("Digite o nome do filme que você deseja assistir: ")
if filme == "the mario":
    print("Ótima escolha! O filme 'The Mario' é uma aventura emocionante que vai te levar para o mundo dos videogames. Prepare-se para muita diversão e ação!") 
elif filme == "Backrooms":
        print("Ótima escolha! O filme 'Backrooms' é um suspense aterrorizante que vai te prender do começo ao fim. Prepare-se para uma experiência assustadora e cheia de mistérios!") 
elif filme == "Jurassic Park":
        print("Ótima escolha! O filme 'Jurassic Park' é um clássico da aventura e ficção científica que vai te levar para um parque temático cheio de dinossauros. Prepare-se para muita emoção e ação!")
else:   print("Desculpe, o filme que você escolheu não está disponível. Por favor, escolha um dos filmes listados.")
print("Agora, vamos calcular o valor do ingresso para o filme que você escolhu.")
valor = 60.00
print("O valor do ingresso para o filme é R$" + str(valor) + ". Aproveite o filme!")

print("qual vai ser a forma de pagamento?")
print ("1 - Cartão de crédito")
print ("2 - Cartão de débito")
print ("3 - Pix")
forma_pagamento = input("Digite o número correspondente à forma de pagamento desejada: ")
if forma_pagamento == "1":
    print("Você escolheu pagar com cartão de crédito. Por favor, insira os dados do seu cartão para finalizar a compra.")
elif forma_pagamento == "2":
    print("Você escolheu pagar com cartão de débito. Por favor, insira os dados do seu cartão para finalizar a compra.")
elif forma_pagamento == "3":
    print("Você escolheu pagar com Pix. Por favor, escaneie o código QR para finalizar a compra.")
else:
   scandir("Desculpe, a forma de pagamento que você escolheu não é válida. Por favor, escolha uma das opções listadas.")