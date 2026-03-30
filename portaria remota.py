print ("Portaria remota, Bom dia !")
print ("identifique-se, com Nome completo e o CPF")
nome = input ( "NOME:")
cpf = input ("CPF:")
if nome.isalpha() and cpf.isdigit():
    print ("Verificando sistema... Acesso Liberado")
else:
    print ("acesso negado")