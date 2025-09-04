from PIL import Image

image_path = './images/astro.jpg'
astro_img = Image.open(image_path)

# print(astro_img, astro_img.size, astro_img.mode, astro_img.format)

img_size = (200, 500)
astro_img_resize = astro_img.resize(img_size)
# print(astro_img_resize.size)
astro_img_resize.save('astro_resize.png', 'png')
# astro_img_resize.show()

astro_img_thumbnail = astro_img
astro_img_thumbnail.thumbnail((300, 400))
astro_img_thumbnail.save('thumbnail.png', 'png')
