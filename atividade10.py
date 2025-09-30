
# Atividade 10 – Conversão de Unidades
# Peça ao usuário um valor em metros.
# Converta e mostre o resultado em centímetros e milímetros.

metros = float(input("Digite o tamanho em metros: "))

centimetros = metros * 100
milimetros = metros * 1000

resultado = centimetros, milimetros
print(f"O resultado em centímetros e milímetros, respectivamente, é: {resultado}.")