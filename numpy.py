import numpy as np
from skimage.metrics import structural_similarity as ssim, peak_signal_noise_ratio as psnr

def evaluate_images(original, reconstructed):
    # Compute SSIM and PSNR
    ssim_score = ssim(original, reconstructed, multichannel=True)
    psnr_score = psnr(original, reconstructed)
    return ssim_score, psnr_score

# Example of evaluation on test images
for original, reconstructed in zip(original_images, reconstructed_images):
    ssim_val, psnr_val = evaluate_images(original, reconstructed)
    print(f'SSIM: {ssim_val}, PSNR: {psnr_val}')
