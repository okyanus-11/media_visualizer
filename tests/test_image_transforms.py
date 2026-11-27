import unittest
from PIL import Image
from image_transforms import transform_image

class ImageTransformTests(unittest.TestCase):
    def test_rotation_swaps_dimensions(self):
        image = Image.new("RGB", (2, 3), "red")
        result = transform_image(image, rotation_degrees=90)
        self.assertEqual(result.size, (3, 2))

    def test_horizontal_flip(self):
        image = Image.new("RGB", (2, 1))
        image.putpixel((0, 0), (255, 0, 0))
        image.putpixel((1, 0), (0, 0, 255))
        result = transform_image(image, flip_horizontal=True)
        self.assertEqual(result.getpixel((0, 0)), (0, 0, 255))
        self.assertEqual(result.getpixel((1, 0)), (255, 0, 0))

    def test_vertical_flip(self):
        image = Image.new("RGB", (1, 2))
        image.putpixel((0, 0), (255, 0, 0))
        image.putpixel((0, 1), (0, 0, 255))
        result = transform_image(image, flip_vertical=True)
        self.assertEqual(result.getpixel((0, 0)), (0, 0, 255))
        self.assertEqual(result.getpixel((0, 1)), (255, 0, 0))

if __name__ == "__main__":
    unittest.main()