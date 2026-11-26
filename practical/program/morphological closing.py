import cv2

img = cv2.imread("C:/Users/Suryatej/OneDrive/Pictures/Screenshot 2026-09-21 210502.png", 0)
kernel = cv2.getStructuringElement(cv2.MORPH_RECT, (5, 5))
closed = cv2.morphologyEx(img, cv2.MORPH_CLOSE, kernel)

cv2.imshow("Original", img)
cv2.imshow("Morphological Closing", closed)
cv2.waitKey(0)
cv2.destroyAllWindows()