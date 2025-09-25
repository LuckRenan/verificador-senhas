# ------------------------------------------------------
# Verificador de Senhas
# Autor: Lucas Dutra
# Data: Setembro/2025
# Descrição: Programa que valida senhas com base em regras:
# - mínimo 8 caracteres
# - pelo menos 1 letra minúscula
# - pelo menos 1 letra maiúscula
# - pelo menos 1 número
# - pelo menos 1 caractere especial
# - não pode conter espaços
# ------------------------------------------------------

print("----------------------------------------------------")
print("Regras para senha:")
print("----------------------------------------------------")
print("Ter pelo menos 8 caracteres")
print("Conter pelo menos uma letra maiúscula")
print("Conter pelo menos uma letra minuscula")
print("Conter pelo menos um número")
print("Conter pelo menos um caractere especial (como !@#$%)")
print("----------------------------------------------------")

rodar = True

while rodar:
	senha = input("Criar senha: ")
	print("----------------------------------------------------")
	#Pegar quantidade de digitos da senha
	q_senha = len(senha)

	#Pegar digitos minúsculo
	s_minusculo = any(s_minu in senha for s_minu in [
    "a", "b", "c", "d", "e", "f", "g", "h", "i", "j", "k", "l", "m",
    "n", "o", "p", "q", "r", "s", "t", "u", "v", "w", "x", "y", "z"
	])

	#Pegar digitos maiusculos
	s_maiusculo = any(s_mai in senha for s_mai in [
    "A", "B", "C", "D", "E", "F", "G", "H", "I", "J", "K", "L", "M",
    "N", "O", "P", "Q", "R", "S", "T", "U", "V", "W", "X", "Y", "Z"
	])

	#Conter pelo menos um número
	s_numero = any(s_num in senha for s_num in ["0", "1", "2", "3", 
	"4", "5", "6", "7", "8", "9"])

	#Conter pelo menos um caractere especial
	s_especial = any(s_esp in senha for s_esp in [
    "!", "@", "#", "$", "%", "^", "&", "*", "(", ")", "-", "_",
    "=", "+", "[", "]", "{", "}", ";", ":", "'", '"', "\\", "|",
    ",", ".", "<", ">", "/", "?", "`", "~"
	])


	#Teste de true ou false
	#print(s_minusculo)
	#print(s_maiusculo)
	#print(s_numero)
	#print(s_especial)


	#IF verifica se a senha contem 8 caracteres e outras verificações:
	if q_senha < 8:
		print("ERRO: sua senha não contem 8 caracteres ou mais")
		print("----------------------------------------------------")
	elif s_minusculo == False:
		print("ERRO: A senha precisa conter ao menos um caracter minúsculo")
		print("----------------------------------------------------")
	elif s_maiusculo == False:
		print("ERRO: A senha precisa conter ao menos um caracter maiúsculo")
		print("----------------------------------------------------")
	elif s_numero == False:
		print("ERRO: A senha precisa conter ao menos um número")
		print("----------------------------------------------------")
	elif s_especial == False:
		print("ERRO: A senha precisa conter ao menos um caracter especial (como !@#$%)")
		print("----------------------------------------------------")
	elif " " in senha:
		print("ERRO: Sua senha não pode conter espaços. Tente novamente!")
		print("----------------------------------------------------")
	else:
		print("A senha foi criada com sucesso!")
		print("----------------------------------------------------")
		rodar = False

	
	
	
		


	
