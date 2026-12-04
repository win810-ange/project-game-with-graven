import pygame 
from pathlib import Path
from random import randint

BASE_DIR = Path(__file__).parent.parent




class Comet(pygame.sprite.Sprite):

    
    def __init__(self, comet_event):
        super().__init__()

        
        #definir l'image associé à cette comette 
        self.image = pygame.image.load(f"{BASE_DIR}/asset/comet.png")

        self.rect = self.image.get_rect()

        self.rect.x = randint(0, 1080)
        self.rect.y = randint(0, 50)
        self.velocity = randint(1, 3)

        self.comet_event = comet_event


    #supprime les comet
    def remove(self):
        self.comet_event.all_comets.remove(self)

        #ajouter le son 
        self.comet_event.game.sound_manager.play("meteorite")

        if len(self.comet_event.all_comets) == 0:
            print("la pluie de comet est fini !")

            #remetre la barre à zero
            self.comet_event.reset_percent()

            #remettre les monstre
            self.comet_event.game.start()






    #fait tomber les comet
    def fall(self):
        self.rect.y += self.velocity

        #verifie l'ordonné puis appel remove
        if self.rect.y > 500:
            self.remove()

        #surveille la collisionentre meteor et joueur
        if self.comet_event.game.check_collision(
            self, self.comet_event.game.all_players
        ):
            print("joeur touché !")
            self.remove()
            self.comet_event.game.player.damage(20)

            #verifie si les comet ne tombe plus !
            if len(self.comet_event.all_comets) == 0:
                self.comet_event.all_comets.remove(self)
                self.comet_event.reset_percent()
                self.comet_event.all_player = True

    def change_y(self):
        if self.rect.y > 720:
            pass
