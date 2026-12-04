import pygame
from pathlib  import Path

BASE_DIR = Path(__file__).parent.parent



class SoundManager:


  def __init__(self):
    self.sounds = {
      'click':pygame.mixer.Sound(f"{BASE_DIR}/asset/sounds/click.ogg"),
      'game_over':pygame.mixer.Sound(f"{BASE_DIR}/asset/sounds/game_over.ogg"),
      'meteorite':pygame.mixer.Sound(f"{BASE_DIR}/asset/sounds/meteorite.ogg"),
      'tir':pygame.mixer.Sound(f"{BASE_DIR}/asset/sounds/tir.ogg")

    }
  def play(self, name):
    self.sounds[name].play()