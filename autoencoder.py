import matplotlib.pyplot as plt

for i in range(5):
    plt.subplot(1, 2, 1)
    plt.title("Original")
    plt.imshow(test_images[i])
    
    plt.subplot(1, 2, 2)
    plt.title("Reconstructed")
    plt.imshow(reconstructed_images[i])
    
    plt.show()
