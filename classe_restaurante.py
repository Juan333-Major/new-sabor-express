class Restaurante:
#Criando uma classe
    restaurantes = []
     #Onde os objetos instânciados serão adicionados    
    def __init__(self, nome, categoria):
      #Serve para padronizar o ato de instânciar um objeto na classe
       self._nome = nome.title() #Deixando nome como título
       self._categoria = categoria.upper() #Padronizando categorias como maiuscula
       self._ativo = False
       #Categorizando os atributos dos objetos
       Restaurante.restaurantes.append(self)
        #serve para adicionar os restaurantes criados dentro da lista de restaurantes.
    def __str__(self):
        return f'{self._nome} \ {self._categoria}'
    #Serve para transformar os dados da classe em escrita
    
    @classmethod
    def listar_restaurantes(cls):
        print(f'{'Nome do restaurante'.ljust(25)} \ {'Categoria'.ljust(25)} \ {'Status'.ljust(25)}')
        for restaurante in cls.restaurantes:
            print(f'{restaurante._nome.ljust(25)} \ {restaurante._categoria.ljust(25)} \ {restaurante.ativo.ljust(25)}')
    #Irá percorrer a lista e dar print em todos as informações dos restaurantes
   
    @property
    def ativo(self):
        return '☑' if self._ativo else '☒'
    
    def alternar_estado(self):
            self._ativo = not self._ativo

restaurante_praca = Restaurante('praça', 'Gourmet')
restaurante_praca.alternar_estado()
restaurante_pizza = Restaurante('pizza express','Italina')
#Instânciando objetos e colocando seus atributos.

Restaurante.listar_restaurantes()
#Chamando função para mostrar os restaurantes e seus atributos.