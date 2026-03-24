# Wave Distortion Art
### by Rosanera
 
---
 
"Fucked"
-Rosanera
 
Feed it something beautiful and it warps it. Not destroys it. The bones are still there if you know where to look. I run this on references so I never fully know what im drawing from. When you know exactly what something looks like you stop seeing it, you just copy. 
 
I am an artist. This keeps it honest.
 
---
 
## What it does
 
Sine wave warps pixel positions on x and y. Splits rgb channels and throws red and blue opposite directions. Layers an inverted flipped version of your image underneath with its own opposing pull. Both breathe against each other. Color channels oscillate at different phases like they've never met.
 
And then theres a percentage chance a glitch hits. Pixels corrupt, rows flip, chaos enters the frame and its gone.
 
Every frame is slightly different. It never repeats exactly.
 
---
 
## Example
 
Kandinsky's Composition VIII fed in, pulled apart.
 
**Input:**
 
![input](image5.jpg)
 
**Output:**
 
![output](demonstration.gif)
 
---
 
## Setup
 
```bash
pip install matplotlib pillow numpy
```
 
```bash
python wave_distortion.py
```
 
Image has to be in the same folder. It'll ask for the filename.
 
---
 
## Parameters
 
Both intensity values default to 0. Every image needs its own numbers, start somewhere and feel it out.
 
| Variable | What it does |
|---|---|
| `warp_intensity_position` | Spatial pixel shift. 0 = nothing. Try 10-30. |
| `warp_intensity_color` | Color oscillation. 0 = nothing. Try 1-3. |
| `invert_color_chance` | % chance a channel inverts each frame |
| `chance_of_glitch` | % chance glitch enters each frame |
| `glitch_intensity` | How much corrupts when it glitches |
| `row_col_flip_amount` | Rows/columns flipped during a glitch |
| `frame_change_rate_range` | How fast time moves through the distortion |
 
---
 
## Why
 
When you draw from something that wont stay still you stop copying and start interpreting. Thats the whole thing.
Press on sweet rose.
 
---
 
*Rosanera, 2026*