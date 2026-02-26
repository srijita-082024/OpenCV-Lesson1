import cv2



img = cv2.imread("pika.png")


# Split the image into its BGR channels
B,G,R = cv2.split(img)

cv2.imshow("Blue Saturation Image", B)
cv2.waitKey(0)
cv2.imshow("Green Saturation Image", G)
cv2.waitKey(0)
cv2.imshow("Red Saturation Image", R)
cv2.waitKey(0)

cv2.destroyAllWindows()
