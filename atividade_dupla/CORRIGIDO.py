
matricula_cadastrada = 123
senha_cadastrada = 321


def logo_empresa():
    print("\n=== EMPRESA ===")


def cadastrar_cliente():
    logo_empresa()
    print("=== LOGIN ===")

    matricula = int(input("Digite sua matrícula: "))
    senha = int(input("Digite sua senha: "))

    if matricula == matricula_cadastrada and senha == senha_cadastrada:
        print("Login com sucesso!")
        return True
    else:
        print("Cadastro ou senha incorretos.")
        return False


def info_salario():
    salario_base = float(input("Informe seu salário base: "))
    vale_transporte = input("Deseja obter vale-transporte? (sim/não): ").lower()
    vale_refeicao = float(input("Digite o valor do vale-refeição: R$ "))
    dependentes = int(input("Quantos dependentes você tem? "))

    return salario_base, vale_transporte, vale_refeicao, dependentes


def calcular_inss(salario_base):
    if salario_base <= 1621:
        inss = salario_base * 0.075
    elif salario_base <= 2902.84:
        inss = salario_base * 0.09
    elif salario_base <= 4354.27:
        inss = salario_base * 0.12
    else:
        inss = salario_base * 0.14

    return inss


def calcular_irrf(salario_base):
    if salario_base <= 2428.80:
        irrf = 0
    elif salario_base <= 2826.65:
        irrf = salario_base * 0.075
    elif salario_base <= 3751.05:
        irrf = salario_base * 0.15
    elif salario_base <= 4664.68:
        irrf = salario_base * 0.225
    else:
        irrf = salario_base * 0.275

    return irrf


def calcular_vt(vale_transporte, salario_base):
    if vale_transporte == "sim":
        vt = salario_base * 0.06
    else:
        vt = 0

    return vt


def calcular_vr(vale_refeicao):
    vr = salario_base * 0.2
    
    return vale_refeicao


def calcular_plano_de_saude(dependentes):
    if dependentes == 0:
        plano_de_saude = 0
    else:
        plano_de_saude = 150 * dependentes

    return plano_de_saude


def calcular_salario_liquido(salario_base, inss, irrf, vt, vr, plano_de_saude):
    total_desconto = inss + irrf + vt + vr + plano_de_saude

    salario_liquido = salario_base - total_desconto

    return salario_liquido


def exibir_no_contracheque(salario_base, inss, irrf, vt, vr, plano_de_saude):

    salario_liquido = calcular_salario_liquido(
        salario_base, inss, irrf, vt, vr, plano_de_saude
    )

    total_desconto = inss + irrf + vt + vr + plano_de_saude

    print("\n========= CONTRACHEQUE =========")
    print(f"Salário Bruto: R$ {salario_base:.2f}")
    print(f"INSS: R$ {inss:.2f}")
    print(f"IRRF: R$ {irrf:.2f}")
    print(f"Vale-transporte: R$ {vt:.2f}")
    print(f"Vale-refeição: R$ {vr:.2f}")
    print(f"Plano de saúde: R$ {plano_de_saude:.2f}")
    print("--------------------------------")
    print(f"Total de descontos: R$ {total_desconto:.2f}")
    print(f"Salário Líquido: R$ {salario_liquido:.2f}")
    print("================================")


# PROGRAMA PRINCIPAL

while True:

    if cadastrar_cliente():
        break

    print("Tente novamente.")

# Receber informações
salario_base, vale_transporte, vale_refeicao, dependentes = info_salario()

# Realizar cálculos
inss = calcular_inss(salario_base)
irrf = calcular_irrf(salario_base)
vt = calcular_vt(vale_transporte, salario_base)
vr = calcular_vr(vale_refeicao)
plano_de_saude = calcular_plano_de_saude(dependentes)

# Exibir contracheque
print('\n========= CONTRACHEQUE ============')
print(f'Salário Bruto: R${salario_base}')
print(f'INSS: {inss}')
print(f'IRRF: {irrf}')
print(f'VALE_TRANSPORTE: {vt}')
print(f'VALE_REFEIÇÃO: {vr}')
print(f'PLANO_DE_SAÚDE: {plano_de_saude}')
print(f'SALÁRIO LÍQUIDO: { calcular_salario_liquido}')
