''' Programa de para Controle de Agenda de Contatos '''
import os

contatos = [] # Lista que armazenará os contatos
arquivo = ''

def limpar_tela() -> None:
    os.system('cls' if os.name == 'nt' else 'clear')

def abrir_arquivo(nome : str, padrao='r') -> None:
    try :
        arquivo = open(nome, padrao)
    except FileNotFoundError :
        arquivo = open(nome, padrao)
    return arquivo

def novo_contato(nome : str, fone : str) -> dict :
    contato = {
        'nome' : nome,
        'telefone' : fone
    }
    return contato

def carrega_contatos(arquivo) -> None:
    contato_txt = abrir_arquivo(arquivo)
    while True:
        try:
            linha = contato_txt.readline()
            if linha != '' :
                dados_contato = linha.split(',')
                contatos.append(novo_contato(dados_contato[0], dados_contato[1]))
            else:
                break
        except AttributeError:
            break            
    contato_txt.close()

def criar_contato() -> dict:
    limpar_tela()
    nome_contato = input('Digite o nome do Contato: ')
    numero_telefone = input('Digite o numero do Telefone do Contato: ')
    contato = novo_contato(nome_contato, numero_telefone)
    return contato

def salvar_contatos(contato : dict) -> None:
    contato_txt = abrir_arquivo('contatos.txt','a+')
    contato_txt.write(f'{contato["nome"]},{contato["telefone"]}\n')
    contato_txt.close()
    carrega_contatos('contatos.txt')

def inserir_contato() -> None:
    contato = criar_contato()
    contatos.append(contato)
    salvar_contatos(contato)
    input('Contato inserido pressione qualquer tecla!')

def editar_contato() -> None:
    limpar_tela()
    nome = input('Digite o nome para procurar: ')
    posicao = buscar_contato_por_nome(nome)
    if posicao < 0:
        input('Contato não existe!')
    else :
        input(f'{nome} encontrado!')
        contato_novo = criar_contato()
        contatos[posicao] = contato_novo
        print('Contato alterado com sucesso')
        input('Pressione qualquer tecla para continuar')

def buscar_contato_por_nome(nome : str) -> int:
    resultado = -1
    posicao = 0
    for contato in contatos:
        if contato['nome'].lower() == nome.lower():
            resultado = posicao
            return resultado
        posicao += 1
    return resultado

def exibir_lista_de_contatos() -> None:
    limpar_tela()
    if len(contatos) == 0:
        print('#######################################')
        print('Não há contatos na agenda!')
        input('Pressione qualquer tecla para continuar')
    else :
        for contato in contatos :
            print(f'Nome: {contato["nome"]}')
            print(f'Numero: {contato["telefone"]}')
            print('#######################################')

    input('Pressione qualquer teclha para continuar')

def excluir_contato() -> None:
    limpar_tela()
    nome = input('Digite o nome para procurar: ')
    posicao = buscar_contato_por_nome(nome)
    if posicao < 0:
        input('Contato não existe!')
    else :
        contatos.pop(posicao)
        input(f'{nome} Apagado!')

def localizar_por_nome() -> None:
    nome = input('Digite o nome para localizar: ')
    posicao = buscar_contato_por_nome(nome)
    if posicao != -1 :
        print('Dados de Contatos')
        print('##################') 
        print(f'Nome: {contatos[posicao]["nome"]}')
        print(f'Nome: {contatos[posicao]["telefone"]}')
        input('Pressione qualquer tecla para continuar')
    else:
        input('Contato não existe!')

def menu() -> int:
    limpar_tela()
    print('Agenda de Contatos')
    print('##################')
    print('[1] Inserir')
    print('[2] Editar')
    print('[3] Excluir')
    print('[4] Localizar por nome')
    print('[5] Listar telefones')
    print('[6] Sair')
    opcao = input('Sua escolha -> ')
    while not opcao.isnumeric():
        opcao = input('Opçao não é Numero, faça nova escolha -> ')
    return int(opcao)

carrega_contatos('contatos.txt')

while True :
    opcao = menu()
    if opcao == 1 :
        inserir_contato()
    elif opcao == 2 :
        editar_contato()
    elif opcao == 3 :
        excluir_contato()
    elif opcao == 4 :
        localizar_por_nome()
    elif opcao == 5 :
        exibir_lista_de_contatos()
    elif opcao == 6 :
        break;
    else :
        input('Opção inválida')
        
print('Tchau!')

'''
    Alunos que receberão 2 pontos na media final quem escolherem das minhas disciplinas
    1. Monique
    2. Ramily
    3. Rauany
    4. Ana Clara
    5. Talyta
    6. Luís Felipe
    7. Paulo Victor
    8. Gabriel Henay
'''