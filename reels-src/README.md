# Reel sources

10 second vertical reels (1080 x 1920, 30 fps), drawn in the browser frame by frame.

1. `npm install`
2. `python3 snd.py` writes the original soundtrack
3. `python3 r.py flowers test` saves check frames; `python3 r.py flowers full` renders the video
4. Join: `ffmpeg -i flowers_v.mp4 -i flowers.wav -map 0:v -map 1:a -c:v copy -af loudnorm=I=-14:TP=-1.5 -ar 44100 -c:a aac -b:a 192k -shortest -movflags +faststart out.mp4`

Shops, prices and orders in the reels are samples.
