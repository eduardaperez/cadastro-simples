from interface import *
from arquivo import *
from time import sleep

arq = 'cursoemvideo.txt'

if not arquivoExiste(arq):
    criarArquivo(arq)

while True:
    opc = menu(['Ver pessoas cadastradas', 'Cadastrar nova pessoa', 'Sair do Sistema'])
    if opc == 1:
        # Listar conteúdo de um arquivo
        lerArquivo(arq)
    elif opc == 2:
        # Cadastrar pessoas
        cabecalho('NOVO CADASTRO')
        nome = input('Nome: ')
        idade = int(input('Idade: '))
        cadastrar(arq, nome, idade)
    elif opc == 3:
        print('Saindo do sistema', end='')
        pensando()
        cabecalho('Até logo!')
        break
    else:
        print('\033[31mERRO! Digite uma opção válida!\033[m')
    sleep(2)
