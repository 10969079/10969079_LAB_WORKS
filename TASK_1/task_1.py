

'''##### TASK 1 : Image Loading and Grayscale Conversion #####'''

import cv2
import matplotlib.pyplot as plt


# Load the original image
image = cv2.imread('photo.jpeg')  # Ensure the image is loaded

# Check if the image was loaded successfully
if image is None:
    print("Error: Could not load 'photo.jpeg'. Please ensure the file exists and the path is correct.")
else:
    print("Original Image:")
    cv2.imshow('Original Image', image) # Display the original image

    # Convert to grayscale
    gray_image = cv2.cvtColor(image, cv2.COLOR_BGR2GRAY) # Convert the image to grayscale
    print("Grayscale Image:")
    cv2.imshow('Grayscale Image', gray_image) # Display the grayscale image

    # Save grayscale image
    cv2.imwrite('photo_gray.jpeg', gray_image) # Save the grayscale image to a file
    
    # Wait for a key press and close the windows
    cv2.waitKey(0)
    cv2.destroyAllWindows()

