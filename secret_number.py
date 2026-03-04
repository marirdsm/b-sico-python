secret_number = 777

print(
"""
+===================================+
| Bem vindo ao meu jogo, trouxa!    |
| Insira um número inteiro          |
| e adivinhar o número que tenho    |
| escolhidos para você.             |
| Então, qual é o número secreto?   |
+===================================+
""")
number = int(input("Digite o número secreto: "))

while number != secret_number:
    print("Ha ha! Você está preso no meu loop!")
    number = int(input("Tente outro número: "))
    

print("Muito bem, trouxa! Você está livre agora.")
