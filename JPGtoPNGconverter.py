import sys
import os
from pathlib import Path
from PIL import Image

# Grab first and second argument
images_folder = sys.argv[1]
output_folder = sys.argv[2]

# print(f'Two arguments: {images_folder} | {output_folder}')

# check is PNG_dir/ exists, if not create one
if not os.path.exists(output_folder):
  os.makedirs(output_folder)

# loop through Images
for filename in os.listdir(images_folder):
  print(f'Opening the image folder & files')
  img = Image.open(f'{images_folder}{filename}')

  # convert images to PNGf
  print(f'Removing the existing extension from the file')
  remove_extension = os.path.splitext(filename)[0]
  
  # save to the PNG/ folder.
  print(f'Saving to in new {output_folder} directory')
  img.save(f'{output_folder}{remove_extension}.png', 'png')