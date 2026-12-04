import pygame
from pathlib import Path

BASE_DIR = Path(__file__).parent.parent

class Projectile(pygame.sprite.Sprite):


    def __init__(self, player):
        super().__init__()
        self.velocity = 5
        self.image = pygame.image.load(f"{BASE_DIR}/asset/projectile.png")
        self.image = pygame.transform.scale(self.image, (50, 50))
        self.player = player
        self.rect = self.image.get_rect()
        self.rect.x = player.rect.x + 140
        self.rect.y = player.rect.y + 90

        self.origin_image = self.image
        self.angle = 0
    

    def rotate(self):
        self.angle += 12
        self.image = pygame.transform.rotozoom(self.origin_image, self.angle, 1)
        self.rect = self.image.get_rect(center=self.rect.center)
    
    
    def remove(self):
        
        #supprime les projectilles
        self.player.all_projectil.remove(self)



    def move(self):
        #permet de mouvoir
        self.rect.x += self.velocity
        self.rotate()


        for monster in  self.player.game.check_collision(self, self.player.game.all_monsters):
            self.remove()
            monster.damage(self.player.attack)
        #verifie si le projectille a depassé la fenetre
        if self.rect.x >= 1080:
            self.remove()
        