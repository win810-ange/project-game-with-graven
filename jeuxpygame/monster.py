"""
definition de la classe monster 


"""

import pygame
from pathlib import Path
import random
import animation



BASE_DIR = Path(__file__).parent.parent


#class qui va gérer le monstre 
class Monster(animation.AnimateSprite):

    #initialise le monstre 
    def __init__(self, game, name, size, offset=0):
        super().__init__(name, size)
        self.game = game
        self.health = 100
        self.max_health = 100
        self.attack = 0.4
        self.loot_amount = 10
        # self.image = pygame.image.load(f"{BASE_DIR}/asset/mummy.png")

        

        self.rect = self.image.get_rect()
        self.rect.x = 650 + random.randint(0, 300)
        self.rect.y = 450 - offset

        
        self.start_animation()










    def set_speed(self, speed):
        self.default_speed = speed
        self.velocity = random.randint(1, 4)





    def set_loot_amount(self, amount):
       self.loot_amount = amount








    #gere les daumage subit par les monstre
    #renitialise la vie des monstre 
    def damage(self, amount):
        #recevoir les degats
        self.health -= amount

        #verifie la jauge de vie 
        if self.health <= 0:
          self.rect.x = 600 + random.randint(0, 300)
          self.velocity = random.randint(1, self.default_speed)
          self.health = self.max_health
          self.game.add_score(self.loot_amount)



        #verifie si la jauge des comet est plein pour supprimer le monstre 
          if self.game.comet_event.is_full_loaded():
             print("jeux terminé !")
             self.game.all_monsters.remove(self)
             self.game.comet_event.meteor_fall()




        

    #dessiner la jauge de vie 
    #dessiner le background 
    #dessine la couleure qui est lié à la quantité dans self.health 
    def update_image(self):
      #  self.animation = True
       self.animate(loop=True)

    def update_health_bar(self, surface):
        
        

        pygame.draw.rect(surface, (60, 63, 60), [self.rect.x+10, self.rect.y-5, self.max_health, 5])
        pygame.draw.rect(surface, (111, 210, 46), [self.rect.x+10, self.rect.y-5, self.health, 5])
        


    #fait avancer indefiniment le monstre jusqu'à sa collision avec le plyer 
    def forward(self):
        if not self.game.check_collision(self, self.game.all_players):  
          self.rect.x -= self.velocity
        else :
           #infliger des degats (au joueur)
           self.game.player.damage(self.attack)
      

class Mummy(Monster):
   def __init__(self, game):
      super().__init__(game, "mummy", (100, 100))
      self.set_speed(3)
      self.set_loot_amount(10)
      

#definir le monstre du jour alliene
class Alien(Monster):
   def __init__(self, game):
      super().__init__(game, "alien", (300, 300), 130)
      self.health = 250
      self.max_health = 250
      self.set_speed(1)
      self.attack = 0.3
      self.set_loot_amount(20)