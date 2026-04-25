"""
Data Preprocessing & Augmentation Pipeline
For preparing the PlantVillage dataset for CNN training
Handles 10,000+ images with extensive augmentation techniques
"""

import os
import cv2
import numpy as np
from PIL import Image, ImageEnhance, ImageFilter
import random


IMG_SIZE = 224


def preprocess_single_image(image_path, target_size=(IMG_SIZE, IMG_SIZE)):
    """Preprocess a single image for model input"""
    img = cv2.imread(image_path)
    if img is None:
        raise ValueError(f"Cannot read image: {image_path}")

    # Remove background noise
    img = cv2.GaussianBlur(img, (3, 3), 0)

    # Convert to RGB
    img = cv2.cvtColor(img, cv2.COLOR_BGR2RGB)

    # Resize maintaining aspect ratio with padding
    h, w = img.shape[:2]
    scale = min(target_size[0] / h, target_size[1] / w)
    new_h, new_w = int(h * scale), int(w * scale)
    img = cv2.resize(img, (new_w, new_h), interpolation=cv2.INTER_AREA)

    # Pad to target size
    pad_h = (target_size[0] - new_h) // 2
    pad_w = (target_size[1] - new_w) // 2
    img = cv2.copyMakeBorder(img, pad_h, target_size[0] - new_h - pad_h,
                              pad_w, target_size[1] - new_w - pad_w,
                              cv2.BORDER_CONSTANT, value=[0, 0, 0])

    # Normalize to [0, 1]
    img = img.astype(np.float32) / 255.0

    return img


def augment_image(image):
    """Apply random augmentation to a single image (numpy array)"""
    pil_img = Image.fromarray((image * 255).astype(np.uint8))

    # Random rotation
    if random.random() > 0.5:
        angle = random.uniform(-40, 40)
        pil_img = pil_img.rotate(angle, fillcolor=(0, 0, 0))

    # Random flip
    if random.random() > 0.5:
        pil_img = pil_img.transpose(Image.FLIP_LEFT_RIGHT)
    if random.random() > 0.5:
        pil_img = pil_img.transpose(Image.FLIP_TOP_BOTTOM)

    # Random brightness
    if random.random() > 0.5:
        enhancer = ImageEnhance.Brightness(pil_img)
        pil_img = enhancer.enhance(random.uniform(0.7, 1.3))

    # Random contrast
    if random.random() > 0.5:
        enhancer = ImageEnhance.Contrast(pil_img)
        pil_img = enhancer.enhance(random.uniform(0.7, 1.3))

    # Random saturation
    if random.random() > 0.5:
        enhancer = ImageEnhance.Color(pil_img)
        pil_img = enhancer.enhance(random.uniform(0.7, 1.4))

    # Random sharpness
    if random.random() > 0.5:
        enhancer = ImageEnhance.Sharpness(pil_img)
        pil_img = enhancer.enhance(random.uniform(0.5, 2.0))

    # Random blur
    if random.random() > 0.8:
        pil_img = pil_img.filter(ImageFilter.GaussianBlur(radius=random.uniform(0.5, 1.5)))

    # Convert back to numpy
    result = np.array(pil_img).astype(np.float32) / 255.0
    return result


def get_dataset_stats(data_dir):
    """Get statistics about the dataset"""
    stats = {
        'total_images': 0,
        'classes': {},
        'class_count': 0
    }

    if not os.path.exists(data_dir):
        return stats

    for class_name in sorted(os.listdir(data_dir)):
        class_dir = os.path.join(data_dir, class_name)
        if os.path.isdir(class_dir):
            images = [f for f in os.listdir(class_dir)
                     if f.lower().endswith(('.jpg', '.jpeg', '.png', '.bmp'))]
            count = len(images)
            stats['classes'][class_name] = count
            stats['total_images'] += count
            stats['class_count'] += 1

    return stats


def preprocess_dataset(data_dir, output_dir, augment_count=3):
    """
    Preprocess entire dataset with augmentation
    Each image generates augment_count additional augmented copies
    """
    os.makedirs(output_dir, exist_ok=True)
    total_processed = 0

    for class_name in sorted(os.listdir(data_dir)):
        class_dir = os.path.join(data_dir, class_name)
        if not os.path.isdir(class_dir):
            continue

        output_class_dir = os.path.join(output_dir, class_name)
        os.makedirs(output_class_dir, exist_ok=True)

        images = [f for f in os.listdir(class_dir)
                 if f.lower().endswith(('.jpg', '.jpeg', '.png', '.bmp'))]

        for img_name in images:
            img_path = os.path.join(class_dir, img_name)
            try:
                # Original preprocessed
                img = preprocess_single_image(img_path)
                save_path = os.path.join(output_class_dir, img_name)
                cv2.imwrite(save_path, cv2.cvtColor((img * 255).astype(np.uint8), cv2.COLOR_RGB2BGR))

                # Augmented copies
                for i in range(augment_count):
                    aug_img = augment_image(img)
                    aug_name = f"aug{i}_{img_name}"
                    aug_path = os.path.join(output_class_dir, aug_name)
                    cv2.imwrite(aug_path, cv2.cvtColor((aug_img * 255).astype(np.uint8), cv2.COLOR_RGB2BGR))

                total_processed += 1 + augment_count
            except Exception as e:
                print(f"Error processing {img_path}: {e}")

    print(f"Total images processed: {total_processed}")
    return total_processed


if __name__ == '__main__':
    import sys
    if len(sys.argv) > 1:
        data_dir = sys.argv[1]
        output_dir = sys.argv[2] if len(sys.argv) > 2 else data_dir + '_processed'
        stats = get_dataset_stats(data_dir)
        print(f"Dataset: {stats['total_images']} images in {stats['class_count']} classes")
        preprocess_dataset(data_dir, output_dir)
    else:
        print("Usage: python preprocess.py <data_dir> [output_dir]")
