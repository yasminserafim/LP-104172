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

arquivo = 