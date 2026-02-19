import cv2


image = cv2.imread("AK-47.webp")   

if image is None:
    print("Error: Image not found.")
    exit()


sizes = [
    (300, 300),
    (500, 500),
    (800, 600)
]


for i, size in enumerate(sizes):
    resized = cv2.resize(image, size)

    window_name = f"Resized Image {i+1} - {size[0]}x{size[1]}"
    cv2.imshow(window_name, resized)

    output_name = f"resized_{size[0]}x{size[1]}.jpg"
    cv2.imwrite(output_name, resized)


cv2.waitKey(0)
cv2.destroyAllWindows()
