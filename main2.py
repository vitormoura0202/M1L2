import random
caracteres= "+-/*!&$#?=@abcdefghijklnopqrstuvwxyzABCDEFGHIJKLMNOPQRSTUVWXYZ1234567890"
comprimento = int(input("digite o comprimento da senha:"))
senha = ""
for i in range(comprimento):
    senha+= random.choice(caracteres)

print(senha)
