import pygame
from comet import Comet
import time

from random import randint




#créer une classe pour gerer cet evenement à intervalle rgulier 
class CometFallEvent:





    #lors du chargement -- creer un compteur 
    def __init__(self, game):
        self.percent = 0
        self.percent_speed = 15

        self.game = game

        self.all_comets = pygame.sprite.Group()
        self.fall_mode = False







    #ajouter des pourcentage
    def add_percent(self):
        self.percent += self.percent_speed / 100 








        
    #verifie si le jauge est plein
    def is_full_loaded(self):
        return self.percent >= 100






    def reset_percent(self):
        self.percent = 0



    def meteor_fall(self):
        #apparaitre 1 premiere boule de feu
        # self.all_comets.add(Comet(self))
        # self.all_comets.add(Comet(self))
        # self.all_comets.add(Comet(self))
        
        for i in range(0, randint(0, 10)):
            self.all_comets.add(Comet(self))


    #fait tomber la pluie de commet !
    def attempt_fall(self):
        #la jauge d'evenement est totalement chargé 
        if self.is_full_loaded() and len(self.game.all_monsters) == 0:
            print("ça vient !")
            self.meteor_fall()
            # self.reset_percent()
            self.fall_mode = True #activer l'evenement






    def update_bar(self, surface):
        
        #ajouter du pourcentage à la barre 
        self.add_percent()


        #appel de la methode pour declencher la commmet
        # self.attempt_fall()
        
        # barre noir (en arrière plan )
        pygame.draw.rect(surface, (0,0, 0), [
            0, #l'axe des x
            surface.get_height()-50, #axe des y
            surface.get_width(),
            10 #epaisseur de la barre
        ])
        #  barre rouge (jauge d'event)
        pygame.draw.rect(surface, (187 ,11, 11), [
                    0, #l'axe des x
                    surface.get_height()-50, #axe des y
                    (surface.get_width() / 100) * self.percent,
                    10 #epaisseur de la barre
                ])
