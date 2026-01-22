
# 1. Configuração e Inputs

print("--- SISTEMA DE CLASSIFICAÇÃO GAMER ---")

nome = input("Digite seu Nickname (nome de usuário): ")
idade_texto = input("Digite sua idade: ")

# 2. Explorando os Tipos (Debugging)
# É importante ver que o input sempre devolve uma string (texto)
print(f"\nO tipo original da idade é: {type(idade_texto)}")

# 3. Tratamento de Dados
# Precisamos converter o texto '18' para o número 18
idade = int(idade_texto)
print("\nVerificando permissões...")

if idade >= 18:
    print(f"\nBem-vindo(a), {nome}! Você tem acesso ao catálogo +18.")
else:
    # Calculamos quanto tempo falta (lógica matemática simples)
    anos_faltantes = 18 - idade
    print(f"Olá, {nome}. O seu perfil é restrito a jogos livres. ")
    print(f"Volte daqui a {anos_faltantes} ano(s) para acessar o catálogo completo.")

print("\n--- FIM DO SISTEMA ---")

# 4. Testes