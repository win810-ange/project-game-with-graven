# import re 
# from re import *

# for module in dir(re):
#   print("##############################")
#   print(f"for {module} we have: \n")
#   print("-----------------------------")
#   for i in dir(module):
    
#     print(f"| {i}     |")
#   print("---------------")

# print("chaque module est composé d'une class qui possede des methodes ")

# term = 'esprit de leadership est la chose essentiel qui fait la difference entre les grands leader et le suivre ce meme esprit qui se revele par une conscience de soi et une confiance de soi très forte'

from pathlib import Path

print(Path(__file__).parent.parent)