def load_image(image_path):
    """Loads an image from the specified file path."""
    from PIL import Image
    return Image.open(image_path)

def save_image(image, save_path):
    """Saves the given image to the specified file path."""
    image.save(save_path)

def preprocess_image(image):
    """Preprocesses the image for model input, resizing and normalizing as needed."""
    import numpy as np
    image = image.resize((256, 256))  # Example resizing
    return np.array(image) / 255.0  # Normalize to [0, 1]

def create_mask(image_shape, region):
    """Creates a binary mask based on the selected region (upper or lower)."""
    import numpy as np
    mask = np.zeros(image_shape[:2], dtype=np.uint8)
    if region == 'upper':
        mask[:image_shape[0] // 2, :] = 1  # Upper half
    elif region == 'lower':
        mask[image_shape[0] // 2:, :] = 1  # Lower half
    return mask

def apply_mask(image, mask):
    """Applies the binary mask to the image."""
    from PIL import Image
    mask_image = Image.fromarray(mask * 255)  # Convert mask to image
    return Image.composite(image, Image.new('RGB', image.size), mask_image)