import cv2
image = cv2.imread('images (1).jpg')
gray_image = cv2.cvtColor(image, cv2.COLOR_BGR2GRAY)
resized_image = cv2.resize(gray_image, (600, 400))
cv2.imshow("processed_image", resized_image)
key = cv2.waitKey(0)
if key == ord("s"):
    cv2.imwrite('processed.jpg', gray_image)
    print("the gray image has been saved")
else:
    print("image not saved")
cv2.destroyAllWindows()
print(f"resized image is : {resized_image.shape} \n grayscale image : {gray_image.shape}")