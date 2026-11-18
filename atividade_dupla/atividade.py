import os
os.system("cls")

matricula_cadastrada = 123
senha_cadastrada = 321

def logo_empresa():
    print("=== EMPRESA ===")

while True:
    def cadastrar_cliente():
        logo_empresa()
        print("=== CADASTRO ===")
        matricula = int(input("Digite sua matricula: "))
        senha = int(input("Digite sua senha: "))
        if matricula != 123:
            print("Cadastro Errado.")
        elif senha != 321:
            print("Cadastro realizado.")
        else:
            print("Login com sucesso!")
            input('\nPressione ENTER para continuar...')
            

    def info_salario():
        salario_base = float(input("Informe seu salário base: "))
        vale_transporte = input("Deseja obter o vale-transporte? ")
        vale_refeicao = float(input("Digite o valor do seu vale refeição: "))
        dependentes = int(input("Quantos dependentes você tem? "))
    
    def calcular_inss(salario_base):
        if salario_base <= 1621:
            inss = salario_base * 0.075
        elif salario_base <= 2902.84:
            inss = salario_base * 0.09
        elif salario_base <= 4354.27:
            inss = salario_base * 0.12
        else:
            inss = salario_base * 0.14

    def calcular_irrf(salario_base):
        if salario_base <= 2428.80:
            irrf = "Isento"
        elif salario_base <= 2826.65:
            irrf = salario_base * 0.075
        elif salario_base <= 3751.05:
            irrf = salario_base * 0.15
        elif salario_base <= 4664.68:
            irrf = salario_base * 0.225
        else:
            irrf = salario_base * 0.275

    def calcular_vt(vale_transporte,salario_base):
        if vale_transporte == "sim":
            vt = salario_base * 0.06
        else:
            vt = "Isento"

    def calcular_vr(salario_base):
        vr = salario_base * 0.2

    def calcular_plano_de_saude(salario_base,dependentes):
        if dependentes == 0:
            plano_de_saude = "Nada a descontar."
        else:
            plano_de_saude = 150 * dependentes
            

    def calcular_salario_liquido(salario_base,inss,irrf,vt,vr,plano_de_saude):
        total_desconto = salario_base + inss + irrf + vt + vr + plano_de_saude
        return 
        salario_base - total_desconto

    def exibir_no_contracheque(matricula, salario_base, inss, irrf, vt, vr, plano_de_saude):
        # EXIBIR NO PAGAMENTO.
        total_desconto = inss + irrf + vt +vr + vr + plano_de_saude

        print('\n========= CONTRACHEQUE ============')
        print(f'Salário Bruto: R${salario_base}')
        print(f'INSS: {inss}')
        print(f'IRRF: {irrf}')
        print(f'VALE_TRANSPORTE: {vt}')
        print(f'VALE_REFEIÇÃO: {vr}')
        print(f'PLANO_DE_SAÚDE: {plano_de_saude}')
        print(f'SALÁRIO LÍQUIDO: { calcular_salario_liquido}')


