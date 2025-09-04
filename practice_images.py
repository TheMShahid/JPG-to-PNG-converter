from PIL import Image, ImageFilter

img = Image.open('./images/pikachu.jpg')
print(img)
print(img.format)
print(img.size, img.mode)

filtered_image = img.filter(ImageFilter.BLUR)
filtered_image = img.filter(ImageFilter.SMOOTH)
filtered_image = img.filter(ImageFilter.SHARPEN)
gray_image = img.convert('L', )

# filtered_image.save('blur.png', 'png')
print(f'converting a normal image: {img.mode}')
gray_image.save('gray.png', 'png')  
print(f'Image converted to gray color and you will see in a while: {gray_image.mode}')
gray_image.show()

rotate_img = img.rotate(90)
print(f'Image rotated to 90deg: ')
rotate_img.save('rotate.png', 'png')
rotate_img.show()

resize_imge_200by200 = img.resize((200, 200))
resize_imge_200by200.save('resize.png', 'png')
resize_imge_200by200.show()

box = (100, 100, 200, 200)
crop_image = img.crop(box)
crop_image.save('crop.png', 'png')
rotate_img.show()