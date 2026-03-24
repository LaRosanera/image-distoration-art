# author: Rosanera
# title: "Wave Distortion Art"
# date created : 3/23/2026 8:43 AM
# last modified : 3/24/2026 10:35 AM last change: added random variation to the distortion patterns. 
# description: Abstract color and pixel positions. This is used so when drawing an image reference, you never fully know what a image looks like. It is a way to create a unique and dynamic visual experience that can be interpreted in many different ways. The image is distorted in a way that creates a sense of movement and fluidity, making it feel like the image is alive and constantly changing. The colors are also distorted, creating a psychedelic and surreal effect that can evoke different emotions and moods. 
# purpose: I am an artist, and running this program on specific images can help me create abstract artworks from a constantly changing image render.
# matplotlib is used to animate and display the image
# PIL (pillow) loads and converts the image into data
# random is used to add more variation to the distortion patterns
# numpy is used to make the image into a matrix and perform efficient pixel manipulations
import os
import matplotlib.pyplot as plt
import matplotlib.animation as animation
import random
from PIL import Image
import numpy as np


# Starting Variable stats
frame_change_rate_range = (1, 10) # this will be divided by 10 to get a range for the time-based changes. 
x_shift_range = (5, 25) # range for the frequency of the x-axis warping
y_shift_range = (10, 30) # range for the frequency of the y-axis warping
invert_color_chance = 10 # percentage chance to randomly invert one color channel on each frame
chance_of_glitch = 5 # percentage chance to add a random glitch effect on each frame
glitch_intensity = 0.02 # percentage of pixels to glitch when a glitch occurs
row_col_flip_amount = 10 # number of random rows and columns to flip when a glitch occurs
warp_intensity_color = 2 # maximum pixel shift for the warping effect
warp_intensity_position = 20 # maximum pixel shift for the warping effect
frames_amount = 200 # total number of frames in the animation
interval_amount = 50 # time (in milliseconds) between frames in the animation

def get_image_name_input():
    while True:
        name = input("Enter the name of the image file (with extension, e.g., 'image.jpg'): ")
        try:
            Image.open(name)  # Try to open the image to check if it exists
            return name
        except FileNotFoundError:
            print(f"File '{name}' not found. Please try again.")
            print(f"will be looking for the file in: {os.getcwd()}")
def update(frame):
    t = frame * (random.randint(frame_change_rate_range[0], frame_change_rate_range[1]) / 10)
    out = img.copy()
    out2 = img_b.copy()
    #X warp for the main image 
    x_shifts = (warp_intensity_position * np.sin(np.arange(h) / random.randint(x_shift_range[0], x_shift_range[1]) + t)).astype(int)
    for y in range(h):
        out[y] = np.roll(img[y], x_shifts[y], axis=0)

    #Y warp for the main image
    y_shifts = (warp_intensity_position * np.sin(np.arange(w) / random.randint(y_shift_range[0], y_shift_range[1]) + t * 1.3)).astype(int)
    for x in range(w):
        out[:, x] = np.roll(out[:, x], y_shifts[x], axis=0)

    #X warp for the background image 
    x_shifts = (warp_intensity_position * np.sin(np.arange(h) / random.randint(x_shift_range[0], x_shift_range[1]) + t)).astype(int)
    for y in range(h):
        out2[y] = np.roll(img_b[y], x_shifts[y], axis=0)

    #Y warp for the background image
    y_shifts = (warp_intensity_position * np.sin(np.arange(w) / random.randint(y_shift_range[0], y_shift_range[1]) + t * 1.3)).astype(int)
    for x in range(w):
        out2[:, x] = np.roll(out2[:, x], y_shifts[x], axis=0)


    # channel split
    shift = int(frame * 0.8)
    out[:, :, 0] = np.roll(out[:, :, 0], shift, axis=1)
    out[:, :, 2] = np.roll(out[:, :, 2], -shift, axis=1)

    # channel split for the inverted image
    out2[:, :, 0] = np.roll(out2[:, :, 0], -shift, axis=1)
    out2[:, :, 2] = np.roll(out2[:, :, 2], shift, axis=1)
    # color wraparound
    out = (out + frame * 2) % 256 

    # {chance_of_glitch}% chance to add a random glitch
    if random.randint(0, 100) < chance_of_glitch:  
        glitch_mask = np.random.rand(h, w) < glitch_intensity  # 2% of pixels
        out[glitch_mask] = np.random.randint(0, 256, size=(glitch_mask.sum(), 3))
        # flip some random rows and columns for extra chaos
        for _ in range(row_col_flip_amount):
            if random.choice([True, False]):
                out[random.randint(0, h-1)] = np.random.permutation(out[random.randint(0, h-1)])
            else:
                out[:, random.randint(0, w-1)] = np.random.permutation(out[:, random.randint(0, w-1)])

    # sine pulse on each channel with different frequencies and phases. Used for the color distortion effect. The math is designed to create a smooth oscillation between 0.5 and 1.0, which modulates the intensity of each color channel over time.
    
    # invert color channel chance:
    if random.randint(0, 100) < invert_color_chance: 
        channel_to_invert = random.randint(0, 2)
        out[:, :, channel_to_invert] = 255 - out[:, :, channel_to_invert]
    
    out[:, :, 0] *= 0.5 + 0.5 * np.sin(t * warp_intensity_color) 
    out[:, :, 1] *= 0.5 + 0.5 * np.cos(t * warp_intensity_color + 2.1)
    out[:, :, 2] *= 0.5 + 0.5 * np.sin(t * warp_intensity_color + 4.2)

    out2[:, :, 0] *= 0.5 + 0.5 * np.cos(t * warp_intensity_color + 1.5)
    out2[:, :, 1] *= 0.5 + 0.5 * np.sin(t * warp_intensity_color + 3.6)
    out2[:, :, 2] *= 0.5 + 0.5 * np.cos(t * warp_intensity_color + 5.7)
    # editing the alpha from high to low 
    alpha = 0.5 + 0.5 * np.sin(t + 1.5)
    im.set_alpha(alpha)  # update the alpha of the main image for a pulsating effect
    # image update
    im.set_data(out.clip(0, 255).astype(np.uint8))
    im_b.set_data(out2.clip(0, 255).astype(np.uint8))
    return [im]
# Prompt for the image file name
print("Note: image_file must be in the same directory as this script")
name_of_image = get_image_name_input()
img = np.array(Image.open(name_of_image).convert("RGB")).astype(np.float32)
h, w = img.shape[:2]
img_b = 255 - img
img_b  = np.flip(img_b, axis=1)
img_b  = np.flip(img_b, axis=0)

fig, ax = plt.subplots(figsize=(12, 12))
fig.subplots_adjust(left=0, right=1, top=1, bottom=0)

im_b = ax.imshow(img_b.astype(np.uint8), interpolation='bilinear')

im = ax.imshow(img.astype(np.uint8), interpolation='bilinear')
ax.axis('off')
# normal rect area

# Creates the animation
ani = animation.FuncAnimation(fig, update, frames=frames_amount, interval=interval_amount, blit=True)
plt.show()