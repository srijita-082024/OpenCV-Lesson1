import cv2
import os


img = cv2.imread("pika.png", 0)
cv2.imshow("Pikachu in Grayscale", img)
cv2.waitKey(0)


# Load the image again in color mode
img = cv2.imread("pika.png", 1)
cv2.imshow("Original", img)
cv2.waitKey(0)

cv2.destroyAllWindows()
