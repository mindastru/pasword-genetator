import random
r = "+-/*!&$#?=@abcdefghijklnopqrstuvwxyzABCDEFGHIJKLMNOPQRSTUVWXYZ1234567890"
a = int(input("Введите длину пароля"))
f = ""
for i in range(a):
    f += random.choice(r)
print(f)