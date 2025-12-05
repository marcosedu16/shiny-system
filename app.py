import numpy as np

# Parte 1 – Criando Arrays
print("=== PARTE 1 - CRIANDO ARRAYS ===\n")

# 1. Array de 1 a 10
array1 = np.arange(1, 11)
print(f"1. Array de 1 a 10: {array1}")

# 2. Array com números pares de 2 a 20
array_pares = np.arange(2, 21, 2)
print(f"2. Números pares de 2 a 20: {array_pares}")

# 3. Array bidimensional 3x3
array_2d = np.array([[1, 2, 3], [4, 5, 6], [7, 8, 9]])
print(f"3. Array bidimensional 3x3:\n{array_2d}")

# Parte 2 – Acessando Elementos
print("\n=== PARTE 2 - ACESSANDO ELEMENTOS ===\n")

valores = np.array([10, 20, 30, 40, 50])

# 1. Primeiro elemento
print(f"1. Primeiro elemento: {valores[0]}")

# 2. Três últimos elementos
print(f"2. Três últimos elementos: {valores[-3:]}")

# 3. Modificar valor 30 para 35
valores[2] = 35
print(f"3. Array após modificar 30 para 35: {valores}")

# Parte 3 – Funções Úteis do NumPy
print("\n=== PARTE 3 - FUNÇÕES ÚTEIS ===\n")

dados = np.array([12, 45, 67, 23, 89, 56, 33])

# 1. Maior valor
print(f"1. Maior valor: {np.max(dados)}")

# 2. Menor valor
print(f"2. Menor valor: {np.min(dados)}")

# 3. Soma de todos os elementos
print(f"3. Soma total: {np.sum(dados)}")

# 4. Array ordenado
dados_ordenados = np.sort(dados)
print(f"4. Array ordenado: {dados_ordenados}")

# Demonstrando outras operações úteis
print("\n=== OPERAÇÕES ADICIONAIS ===\n")
print(f"Média dos dados: {np.mean(dados)}")
print(f"Mediana dos dados: {np.median(dados)}")
print(f"Desvio padrão: {np.std(dados)}")
print(f"Produto dos elementos: {np.prod(dados)}")

# Criando arrays com outras funções úteis
print("\n=== OUTROS MÉTODOS DE CRIAÇÃO ===\n")
zeros = np.zeros((2, 3))
print(f"Array de zeros 2x3:\n{zeros}")

uns = np.ones((3, 2))
print(f"\nArray de uns 3x2:\n{uns}")

identidade = np.eye(4)
print(f"\nMatriz identidade 4x4:\n{identidade}")

# Operações matemáticas com arrays
print("\n=== OPERAÇÕES MATEMÁTICAS ===\n")
a = np.array([1, 2, 3])
b = np.array([4, 5, 6])
print(f"Array a: {a}")
print(f"Array b: {b}")
print(f"Soma: {a + b}")
print(f"Subtração: {a - b}")
print(f"Multiplicação: {a * b}")
print(f"Divisão: {b / a}")