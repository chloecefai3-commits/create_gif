import imageio.v3 as iio
#contains location of images
filenames  = ['nyan-cat1.png', 'nyan-cat2.png', 'nyan-cat3.png']
#used to store image data
images = []
#for loop to go thorugh file paths and read images using imageio librarys .imread() method:
#the .imread() methods loads an image based on the file path.
for filename in filenames:
    images.append(iio.imread(filename))
#now the images list has all the images

#use .imwrite() method to turn the images into a gif
iio.imwrite('nyan-cat.gif', images, duration = 150, loop = 0)
#this takes in four arguments
#'charlie' this is the name you want to give to your new gif file
#images: the list containing the image data
#duration = 500: how long each picture should show in milliseconds
# loop = 0 how many times the gif should repeat (0 means forever)


# to make this work images to ahev same dimensions adn channel counts 
# you can go into the file drectory in our case create_gif then type in the terminal python3.13 create_gif.py then that will create the gif