from PIL import Image

imagepath = '/root/image_similarity_search/test/Afghan_hound/n02088094_4261.JPEG'

path2 = '/root/image_similarity_search/object/000000009769.jpg'

Image.open(imagepath).convert("RGB")