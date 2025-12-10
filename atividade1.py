login_salvo = "admin_ti"
senha_salva = "sistema@123"

login_digitado = input ("Digite seu Login: ")
senha_digitada = input ("Digite sua senha: ")
if login_salvo == login_digitado and senha_salva == senha_digitada:
    print("Acesso Concedido.Bem-vindo ao Painel de Controle")
elif login_digitado == "guest" or senha_digitada == "123456":
    print("Acesso Negado Credenciais de Baixo Risco ou padrão de segurança")
else:
    print ("Erro de Acesso: Login ou Senha Inválidos")