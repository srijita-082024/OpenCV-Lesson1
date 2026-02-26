import cv2
import os

# Load the image in grayscale
img = cv2.imread("pika.png", 0)
cv2.imshow("Pikachu in Grayscale", img)
cv2.waitKey(0)

cv2.destroyAllWindows()