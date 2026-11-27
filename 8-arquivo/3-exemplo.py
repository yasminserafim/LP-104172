from dataclasses import dataclass
import os
os.system("cls")

@dataclass
class Fornecedor:
    nome : str
    email : str
    telefone : str
    endereco : str

quantidade_fornecedores = 2

lista_fornecedores = []

for i in range(quantidade_fornecedores):
    novo_fornecedor = Fornecedor(
        nome = input('Digite seu nome: '),
        email = input('Digite seu email: '),
        telefone = input('Digite seu telefone: '),
        endereco = input('Digite seu endereço: ')
    )
    lista_fornecedores.append(novo_fornecedor)

    arquivo = "dados_fornecedor.csv"
    with open(arquivo, 'a') as arquivo_fornecedor:
        for fornecedor in lista_fornecedores:
            arquivo_fornecedor.write(f'{fornecedor.nome}, {fornecedor.email}, {fornecedor.telefone}, {fornecedor.endereco}\n')

    print('Fornecedor cadastrado.')

print('\nExibindo dados dos clientes: ')
for cliente in lista_fornecedores:
    print(f'Nome: {fornecedor.nome}')
    print(f'E-mail: {fornecedor.email}')
    print(f'Telefone: {fornecedor.telefone}')
    print(f'Endereço: {fornecedor.endereco}')
    print('=========================')
