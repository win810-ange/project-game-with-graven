"""
initialise le joueur 

et defini tout les propriété associéles deplacement le daumage subit 

"""

import pygame
from pathlib import Path
from projectile import Projectile
import animation


BASE_DIR = Path(__file__).parent.parent

#class joueur
class Joueur(animation.AnimateSprite):
    
    def __init__(self, game):
        super().__init__('player')
        self.game = game
        self.health = 100
        self.max_health = 100
        self.attack = 50
        self.velocity = 10      
        self.all_projectil = pygame.sprite.Group() 
        
        
        # self.image = pygame.image.load(f"{BASE_DIR}/asset/player.png") 


        self.rect = self.image.get_rect()
        self.rect.x = 400
        self.rect.y = 400
        


    #mettre à jour l'image
    def update_image(self):
        self.animate()
        # self.animation = False


    #defini comment le joeur est affecté !
    def damage(self, amount):
        if self.health - amount > amount:
            self.health -= amount
        else:
            #si le joueur n'a plus de point de vie
            self.game.game_over()
        


    #defini la bar 
    def update_health_bar(self, surface, color):     
        #dessiner la bar de vie
        pygame.draw.rect(surface, (63, 60, 63), [self.rect.x+50, self.rect.y-15, self.max_health, 5])
        print(color)
        pygame.draw.rect(surface, color, [self.rect.x+50, self.rect.y-15, self.health, 5])
    

        
        




    def move_right(self):
        if not self.game.check_collision(self, self.game.all_monsters):
            self.rect.x += self.velocity
        

    def move_left(self):
        self.rect.x -= self.velocity

    def launch_projectile(self):
        #lance le projectile *
        self.all_projectil.add(Projectile(self))
        self.game.sound_manager.play("tir")

        #initie l'animation 
        self.start_animation()



    def special_lunch(self):
        pass


    def jump(self):
        self.rect.y += 5
