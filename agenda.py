
contatos = []


def criar_contato() -> dict:
    #limpar_tela()
    nome_contato = input('Digite o nome do Contato: ')
    numero_telefone = input('Digite o numero do Telefone do Contato: ')
    contato = {
        'nome' : nome_contato,
        'telefone' : numero_telefone
    }
    return contato

def inserir_contato() -> None:
    contato = criar_contato()
    contatos.append(contato)
    input('Contato inserido pressione qualquer tecla!')


def menu() -> int:
    #limpar_tela()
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
menu()