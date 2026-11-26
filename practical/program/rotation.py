import cv2

img = cv2.imread("C:/Users/Suryatej/OneDrive/Pictures/Screenshot 2026-09-21 210502.png")
rot = cv2.rotate(img, cv2.ROTATE_90_COUNTERCLOCKWISE)

cv2.imshow("Original", img)
cv2.imshow("Rotated 270 CW", rot)
cv2.imwrite("rotated_270.jpg", rot)
cv2.waitKey(0)
cv2.destroyAllWindows()