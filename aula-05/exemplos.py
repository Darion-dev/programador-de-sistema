nome_usuario = "Darion"
# nome_usuario o nome da variavel
# "Darion" o valor da variavel

idade = 48

nome_02 = str("Darion")
# str == string

#INT
nome_02= int(45)
email = 'Darionjuliano@gmail.com'

#float
preco = 5.99
preco_ = float(10.99)

# BOOLEAN

maior_idade = False
menor_idade = True

#ARRAY _ LISTA

compras = ["Banana","Melancia","Abacaxi","Arroz","Abobora"]
valores = [10, 4.5, 7.98, 12, -55, -4.8]

#tupla

valores_fixos = ("Darion", 48)

idade_fixas= (17, 23, 18, 42, 59)
 
#dicionario

ficha_usuario = {"nome": "dari", "idade": 48,"ativo":True}
#                 chave : valor, chave : valor, chave : valor

# FUNÇOES

def helloworld(nome):
    # virgula do payton é a mesma coisa do ponto do php na impressão
    print("óla", nome, "seja bem-vindo!")
    print(f"óla {nome} seja bem-vindo!")

helloworld(nome_usuario)

def helloworld_2(nome):
    # virgula do payton é a mesma coisa do ponto do php na impressão
    print("óla seja bem-vindo")

    helloworld_2(nome_usuario)
    #CLASSE ->Utilizando em POO

class Usuario():
    def __init__(self, nome, idade , email):
        self.nome = nome
        self.idade = idade
        self.email = email
    def __str__(self):
        return f"ola meu nome é {self.nome}, tenho {self.idade} anos de idade e meu email é o: {self.email}!"            
        # funcao retorno padrão
        

usuario01 = Usuario("darion", 48, "dari@gmail.com")
print(usuario01)

print("Hello word!") #Imprimindo um comentario

nome = "Robervane"

print("Meu nome é", nome) # Imprimindo o valor de uma variavel

print("Óla", nome, "seu documento esta com a idade de:", idade)

