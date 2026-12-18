nome = input("Digite o seu nome completo: ")
dividido = nome.split()

print(f"Seu nome em letras maiúsculas fica {nome.upper()}")
print(f"Seu nome em letras minúsculas fica {nome.lower()}")
print(f"O seu nome tem {len(nome)} letras")
print(f"O seu nome sem espaços tem {len(nome.replace(' ', ''))} letras")
print(f"O seu primeiro nome é {dividido[0]}")
print(f"O seu segundo nome é {dividido[1]}")