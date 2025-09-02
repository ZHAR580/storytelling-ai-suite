from realesrgan import RealESRGAN
from PIL import Image
import torch

def upscale_image(input_path, output_path, scale=4):
    device = torch.device('cuda' if torch.cuda.is_available() else 'cpu')
    model = RealESRGAN(device, scale)
    model.load_weights(f'weights/RealESRGAN_x{scale}.pth')
    image = Image.open(input_path).convert('RGB')
    sr_image = model.predict(image)
    sr_image.save(output_path)
