import imageio.v3 as iio

filenames = [
    "assets/frame_1.png",
    "assets/frame_2.png",
    "assets/frame_3.png",
    "assets/frame_4.png",
    "assets/frame_5.png"
]

images = []

for filename in filenames:
    images.append(iio.imread(filename))

iio.imwrite("turtle_walk.gif", images, duration = 500, loop = 0)