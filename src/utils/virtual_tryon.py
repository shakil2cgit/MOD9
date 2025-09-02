from PIL import Image
import requests
import base64
import io

def image_file_to_base64(image_path):
    with open(image_path, 'rb') as f:
        image_data = f.read()
    return base64.b64encode(image_data).decode('utf-8')

def inpaint_image(image_path, mask_path, prompt, negative_prompt, api_key):
    url = "https://api.segmind.com/v1/sdxl-inpaint"
    
    data = {
        "image": image_file_to_base64(image_path),
        "mask": image_file_to_base64(mask_path),
        "prompt": prompt,
        "negative_prompt": negative_prompt,
        "samples": 1,
        "scheduler": "DDIM",
        "num_inference_steps": 25,
        "guidance_scale": 7.5,
        "seed": 12467,
        "strength": 0.9,
        "base64": False
    }
    
    headers = {'x-api-key': api_key}
    
    response = requests.post(url, json=data, headers=headers)
    if response.status_code == 200:
        return response.content
    else:
        raise Exception(f"Error in inpainting: {response.content}")

def load_image_from_bytes(image_bytes):
    image_stream = io.BytesIO(image_bytes)
    return Image.open(image_stream)