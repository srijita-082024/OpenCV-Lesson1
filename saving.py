import cv2
import os

# Save the image
img = cv2.imread("pika.png", 0)
saved_directory = "C:/outputs"
os.chdir(saved_directory)
cv2.imwrite("pikaBlackWhite.png", img)
print(f"Successfully saved pikaBlackWhite.png")
cv2.destroyAllWindows()
