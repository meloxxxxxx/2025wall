import os
import random
from PIL import Image, ImageDraw
import numpy as np
random.seed = 42

def show_preview(binary_matrix, target_size):
    zoom = 20
    preview_size = (target_size[0] * zoom, target_size[1] * zoom)
    preview = Image.new('RGB', preview_size, (255, 255, 255))
    draw = ImageDraw.Draw(preview)
    
    for y in range(target_size[1]):
        for x in range(target_size[0]):
            color = (0, 0, 0) if binary_matrix[y, x] == 1 else (255, 255, 255)
            draw.rectangle(
                [x * zoom, y * zoom, (x + 1) * zoom, (y + 1) * zoom],
                fill=color,
                outline=(200, 200, 200)
            )
    
    preview.show(title="Binary Matrix Preview")

def image_to_binary_matrix(image_path, target_size, threshold=128, preview=False):
    img = Image.open(image_path).convert('L')
    img = img.resize(target_size)
    img_array = np.array(img)
    binary_matrix = (img_array > threshold).astype(int)
    
    if preview:
        show_preview(binary_matrix, target_size)
    
    return binary_matrix

def crop_to_square(image):
    width, height = image.size
    min_dim = min(width, height)
    left = (width - min_dim) / 2
    top = (height - min_dim) / 2
    right = (width + min_dim) / 2
    bottom = (height + min_dim) / 2
    return image.crop((left, top, right, bottom))

def create_photo_collage(binary_matrix, image_folder, output_size=(2000, 2000)):
    image_files = [f for f in os.listdir(image_folder) if f.lower().endswith(('png', 'jpg', 'jpeg'))]
    if not image_files:
        raise ValueError("No image found")
    
    images = []
    for file in image_files:
        try:
            img = Image.open(os.path.join(image_folder, file))
            img = crop_to_square(img)
            images.append(img)
        except:
            continue
    
    if not images:
        raise ValueError("Unabel to load images")
    
    total_cells = np.sum(binary_matrix)
    
    image_pool = images.copy()
    random.shuffle(image_pool)
    
    repeat_times = max(1, total_cells // len(images) + 1)
    
    selected_images = []
    for _ in range(repeat_times):
        random.shuffle(images)
        selected_images.extend(images)
    
    rows, cols = binary_matrix.shape
    cell_width = output_size[0] // cols
    cell_height = output_size[1] // rows
    
    collage = Image.new('RGB', output_size, (255, 255, 255))
    
    img_index = 0
    
    for i in range(rows):
        for j in range(cols):
            if binary_matrix[i, j] == 1:
                img = selected_images[img_index % len(selected_images)]
                img_index += 1
                
                img = img.resize((cell_width, cell_height))
                position = (j * cell_width, i * cell_height)
                collage.paste(img, position)
    
    return collage

if __name__ == "__main__":
    #template_image = "template1.png" 
    #binary_matrix = image_to_binary_matrix(template_image, target_size=(100, 100), threshold=180, preview=True)

    matrix_text = '''
[[1 1 1 1 1 1 1 1 1 1 1 1 1 1 1 1 1 1 1 1 1] 
[1 1 1 1 1 1 1 1 1 1 1 1 1 1 1 1 1 1 1 1 1] 
[1 1 1 1 1 1 1 1 1 1 1 1 1 1 1 1 1 1 1 1 1] 
[1 1 1 1 1 1 1 1 1 1 1 1 1 1 1 1 1 1 1 1 1] 
[1 1 1 1 1 1 1 1 1 1 1 1 1 1 1 1 1 1 1 1 1] 
[1 1 1 1 1 1 1 1 1 1 1 1 1 1 1 1 1 1 1 1 1] 
[1 1 1 1 1 1 1 1 1 1 1 1 1 1 1 1 1 1 1 1 1] 
[1 1 1 1 1 1 1 1 1 1 1 1 1 1 1 1 1 1 1 1 1] 
[1 1 1 0 0 0 1 0 0 0 1 0 0 0 1 0 0 0 1 1 1] 
[1 1 1 1 1 0 1 0 1 0 1 1 1 0 1 0 1 1 1 1 1] 
[1 1 1 0 0 0 1 0 1 0 1 0 0 0 1 0 0 0 1 1 1] 
[1 1 1 0 1 1 1 0 1 0 1 0 1 1 1 1 1 0 1 1 1] 
[1 1 1 0 0 0 1 0 0 0 1 0 0 0 1 0 0 0 1 1 1] 
[1 1 1 1 1 1 1 1 1 1 1 1 1 1 1 1 1 1 1 1 1] 
[1 1 1 1 1 1 1 1 1 1 1 1 1 1 1 1 1 1 1 1 1] 
[1 1 1 1 1 1 1 1 1 1 1 1 1 1 1 1 1 1 1 1 1] 
[1 1 1 1 1 1 1 1 1 1 1 1 1 1 1 1 1 1 1 1 1] 
[1 1 1 1 1 1 1 1 1 1 1 1 1 1 1 1 1 1 1 1 1] 
[1 1 1 1 1 1 1 1 1 1 1 1 1 1 1 1 1 1 1 1 1] 
[1 1 1 1 1 1 1 1 1 1 1 1 1 1 1 1 1 1 1 1 1] 
[1 1 1 1 1 1 1 1 1 1 1 1 1 1 1 1 1 1 1 1 1]]
'''
    binary_matrix = np.array(eval(matrix_text.replace(" ", ",")))
    #show_preview(binary_matrix)


    image_folder ="images"
    output = create_photo_collage(binary_matrix, image_folder, output_size=(2100, 2100))
    
    output.save("results/2025wall.jpg")
    output.show()