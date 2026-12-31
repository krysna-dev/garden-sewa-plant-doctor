from PIL import Image
from doctor import check_plant

img = Image.open("test_images/leaf.jpg")
result = check_plant(img)
print(result)