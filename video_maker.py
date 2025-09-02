from moviepy.editor import ImageSequenceClip
import os

def make_video(image_folder, output_file="story.mp4", fps=2):
    files = sorted([os.path.join(image_folder, f) for f in os.listdir(image_folder) if f.endswith('.png')])
    clip = ImageSequenceClip(files, fps=fps)
    clip.write_videofile(output_file, codec="libx264")
