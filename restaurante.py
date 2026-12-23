class Restaurante:
#Criando uma classe
    restaurantes = []
     #Onde os objetos instânciados serão adicionados    
    def __init__(self, nome, categoria):
      #Serve para padronizar o ato de instânciar um objeto na classe
       self.nome = nome
       self.categoria = categoria
       self._ativo = False
       #Categorizando os atributos dos objetos
       Restaurante.restaurantes.append(self)
        #serve para adicionar os restaurantes criados dentro da lista de restaurantes.
    def __str__(self):
        return f'{self.nome} \ {self.categoria}'
    #Serve para transformar os dados da classe em escrita
    
    def listar_restaurantes():
        print(f'{'Nome do restaurante'.ljust(25)} \ {'Categoria'.ljust(25)} \ {'Status'.ljust(25)}')
        for restaurante in Restaurante.restaurantes:
            print(f'{restaurante.nome.ljust(25)} \ {restaurante.categoria.ljust(25)} \ {restaurante.ativo.ljust(25)}')
    #Irá percorrer a lista e dar print em todos as informações dos restaurantes
    @property
    def ativo(self):
        return '☑' if self._ativo else '☒'

restaurante_praca = Restaurante('Praça', 'Gourmet')
restaurante_pizza = Restaurante('Pizza Express','Italina')
#Instânciando objetos e colocando seus atributos.

Restaurante.listar_restaurantes()
#Chamando função para mostrar os restaurantes e seus atributos.