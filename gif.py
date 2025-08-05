import imageio.v3 as iio
from PIL import Image
import numpy as np


filenames = ['image1.png','image2.png']
images = []

TARGET_SIZE = (300, 300)


for filename in filenames:
    img = Image.open(filename).resize(TARGET_SIZE)
    images.append(np.array(img))

iio.imwrite('new.gif',images,duration = 500, loop = 0)
