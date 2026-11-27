from PIL import Image

def transform_image(image, rotation_degrees=0, flip_horizontal=False, flip_vertical=False):
    result = image.copy()
    if rotation_degrees:
        result = result.rotate(rotation_degrees, expand=True)
    if flip_horizontal:
        result = result.transpose(Image.Transpose.FLIP_LEFT_RIGHT)
    if flip_vertical:
        result = result.transpose(Image.Transpose.FLIP_TOP_BOTTOM)
    return result