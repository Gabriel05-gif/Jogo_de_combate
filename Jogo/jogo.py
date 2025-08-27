from heroi import Heroi
from inimigo import Inimigo
    
class Jogo:
    def __init__(self):
        self.heroi = Heroi("Heroi", 100, 5, "Super Força")
        self.inimigo = Inimigo("Morcego", 100, 5, "Voador")

    def iniciar_batalha(self):
        print("Iniciando Batalha!")
        while self.heroi.get_vida() > 0 and self.inimigo.get_vida() > 0:
            print("\nDetalhes dos Personagens:")
            print(self.heroi.exibir_detalhes())
            print(self.inimigo.exibir_detalhes())

            input("Pressione Enter para atacar...")
            escolha = input("Escolha (1 - Ataque Normal, 2 - Ataque Especial): ")

            if escolha == '1':
                self.heroi.atacar(self.inimigo)
            elif escolha == '2':
                self.heroi.ataque_especial(self.inimigo)
            else: 
                print("Escolha inválida! Escolha novamente.")
        
            if self.inimigo.get_vida() > 0:
                self.inimigo.atacar(self.heroi)

        if self.heroi.get_vida() > 0:
            print("\nParabéns, você venceu a batalha!")
        else: 
            print("\nVocê foi derrotado!")

jogo = Jogo()
jogo.iniciar_batalha()