

'''##### TASK 2 : Color Space Conversion and Histogram #####'''

import cv2
import matplotlib.pyplot as plt


# Load a color image
image = cv2.imread('photo.jpeg')

# Check if the image was loaded successfully
if image is None:
    print("Error: Could not load 'photo.jpeg' for Task 2. Please ensure the file exists and the path is correct.")
else:
    # Convert to Grayscale
    gray = cv2.cvtColor(image, cv2.COLOR_BGR2GRAY) #converts the image to grayscale
    cv2.imwrite('photo_grayscale.jpeg', gray)      #saves image

    # Convert to HSV
    hsv = cv2.cvtColor(image, cv2.COLOR_BGR2HSV)
    cv2.imwrite('photo_hsv.jpeg', hsv)

    # Convert to LAB
    lab = cv2.cvtColor(image, cv2.COLOR_BGR2LAB)
    cv2.imwrite('photo_lab.jpeg', lab)

    # Display all images using cv2_imshow
    print("Displaying images for Task 2:")
    print("Original Image:")
    cv2.imshow('Original Image', image)
    print("Grayscale Image:")
    cv2.imshow('Grayscale Image', gray)
    print("HSV Image:")
    cv2.imshow('HSV Image', hsv)
    print("LAB Image:")
    cv2.imshow('LAB Image', lab)
    
    # Wait for a key press and close the windows
    cv2.waitKey(0)
    cv2.destroyAllWindows()

    # Plot and display histogram for grayscale
    plt.hist(gray.ravel(), bins=256, range=[0, 256], color='gray')
    plt.title('Grayscale Histogram')
    plt.xlabel('Pixel Intensity')
    plt.ylabel('Frequency')
    plt.grid(True)
    plt.show()
