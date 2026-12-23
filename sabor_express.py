import os

restaurantes = [{'nome':'Praça', 'categoria':'Japonesa', 'ativo':False}, 
                {'nome':'Jangada','categoria':'Buteco', 'ativo':True},
                {'nome':'Suprema Pizza','categoria':'Italiana', 'ativo':True}]

def exibir_nome_do_programa():
    '''Essa função apresenta o nome da aplicação'''
    
    print('''
░██████╗░█████╗░██████╗░░█████╗░██████╗░  ███████╗██╗░░██╗██████╗░██████╗░███████╗░██████╗░██████╗
██╔════╝██╔══██╗██╔══██╗██╔══██╗██╔══██╗  ██╔════╝╚██╗██╔╝██╔══██╗██╔══██╗██╔════╝██╔════╝██╔════╝
╚█████╗░███████║██████╦╝██║░░██║██████╔╝  █████╗░░░╚███╔╝░██████╔╝██████╔╝█████╗░░╚█████╗░╚█████╗░
░╚═══██╗██╔══██║██╔══██╗██║░░██║██╔══██╗  ██╔══╝░░░██╔██╗░██╔═══╝░██╔══██╗██╔══╝░░░╚═══██╗░╚═══██╗
██████╔╝██║░░██║██████╦╝╚█████╔╝██║░░██║  ███████╗██╔╝╚██╗██║░░░░░██║░░██║███████╗██████╔╝██████╔╝
╚═════╝░╚═╝░░╚═╝╚═════╝░░╚════╝░╚═╝░░╚═╝  ╚══════╝╚═╝░░╚═╝╚═╝░░░░░╚═╝░░╚═╝╚══════╝╚═════╝░╚═════╝░
          ''')

def exibir_opcoes():
    '''Essa função lista as opções da aplicação'''
    
    print('1. Cadastrar restaurante')
    print('2. Listar restaurantes')
    print('3. Alternar estado do restaurante')
    print('4. Sair\n')

def finalizando_app():
    '''Essa função encerra a aplicação'''
    
    exibir_subtitulo('Finalizando o app')
    
def voltar_ao_menu_principal():
    '''Essa função retorna o usuário para o menu principal após pressionar 
    qualquer tecla'''
    
    input('\nDigite um tecla para voltar ao menu principal: ')    
    main()   
    
def opcao_invalida():
    '''Essa função retorna a mensagem de seleção de opção inválida, e 
    retorna para o menu principal'''
    
    print('Opção Inválida!\n')
    voltar_ao_menu_principal()
    
def exibir_subtitulo(texto):
    '''Essa função é responsável por apresentar o subtítulo de cada opção 
    escolhida no menu principal'''
    os.system('cls')
    linha = '*' * (len(texto))
    print(linha)
    print(texto)
    print(linha)
    print()

def cadastrar_novo_restaurante():
    '''Essa função é responsável por cadastrar um novo restaurante
    
    Inputs:
    - Nome do restaurante
    - Categoria
    
    Outputs:
    - Adiciona um novo restaurante a lista de restaurantes
    
    '''
    exibir_subtitulo('Cadastro de novos restaurantes')
    nome_do_restaurante = input('Digite o nome do restaurante que deseja cadastrar: ')
    categoria = input(f'Digite o nome da categoria do restaurante {nome_do_restaurante}: ')
    dados_do_restaurante = {'nome':nome_do_restaurante, 'categoria':categoria, 'ativo':False}
    restaurantes.append(dados_do_restaurante)
    print(f'\nO restaurante {nome_do_restaurante} foi cadastrado com sucesso!')
    voltar_ao_menu_principal()
    
def listar_restaurantes():
    '''Essa função lista os restaurantes cadastrados
    
    Outputs:
    - Lista os restaurantes cadastrados
    
    '''
    exibir_subtitulo('Listando os restaurantes')
    
    print(f'{'Nome do restaurante'.ljust(22)} | {'Categoria'.ljust(20)} | {'Status'}')
    
    for restaurante in restaurantes:
        nome_restaurante = restaurante['nome']
        categoria = restaurante['categoria']
        ativo = 'ativo' if restaurante['ativo'] else 'desativado'
        
        print(f'- {nome_restaurante.ljust(20)} | {categoria.ljust(20)} | {ativo}')
        
    voltar_ao_menu_principal()
    
def alternar_estado_restaurante():
    '''Essa função permite ao usuário alterar o estado do restaurante
    
    Inputs:
    - Nome do restaurante que deseja alternar o seu estado
    
    '''
    exibir_subtitulo('Alterar estado do restaurante')
    nome_restaurante = input('Digitar o nome do restaurante de deseja alternar o estado: ')
    restaurante_encontrado = False
    
    for restaurante in restaurantes:
        if nome_restaurante == restaurante['nome']:
            restaurante_encontrado = True
            restaurante['ativo'] = not restaurante['ativo']
            mensagem = f'O restaurante {nome_restaurante} foi ativo com sucesso' if restaurante['ativo'] else f'O restaurante {nome_restaurante} foi desativado com sucesso'
            print(mensagem)
    if not restaurante_encontrado:
        print('O restaurante não foi encontrado')
    voltar_ao_menu_principal()

def escolher_opcao():
    '''Essa função que recebe qual opção o usuário irá escolher
    
    Inputs:
    - A opção que deseja escolher
    
    Outputs:
    - A Função de acordo com a opção escolhida
    
    '''
    opcao_escolhida = int(input('Escolha um opção: '))
    
    try:
        if opcao_escolhida == 1:
            cadastrar_novo_restaurante()
        elif opcao_escolhida == 2:
            listar_restaurantes()
        elif opcao_escolhida == 3:
            alternar_estado_restaurante()
        elif opcao_escolhida == 4:
            finalizando_app()
        else:
            opcao_invalida()
    except:
        opcao_invalida()
    
    
def main():
    '''Função que exibe o menu principal da aplicação
    
    Outputs:
    - Exibe nome do programa
    - Exibe as opções de escolha
    
    Inputs:
    - Inserir a opção que desejar
    
    '''
    os.system('cls')
    exibir_nome_do_programa()
    exibir_opcoes()
    escolher_opcao()
    
    
if __name__ == '__main__':
    main()