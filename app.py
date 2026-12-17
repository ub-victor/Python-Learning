from pathlib import Path

import utils.transport
import utils.session
# from  ecommerce.shipping import calc_shipping

# calc_shipping()
# path = Path('ecommerce') # ecommerce folder in the current directory
# create = Path("email")

# print(path.exists()) # Check if a folder exist

# print(create.mkdir()) # it will show in the terminal none but the folder will  be created
# create.rmdir() # to delete a form

path = Path()
# for file in path.glob('*'): # all the files and module
for file in path.glob('*py'):
    print(file)