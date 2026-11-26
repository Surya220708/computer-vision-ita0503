import cv2, numpy as np

img = cv2.imread("C:/Users/Suryatej/OneDrive/Pictures/Screenshot 2026-09-21 210502.png")
hsv = cv2.cvtColor(img, cv2.COLOR_BGR2HSV)
mask = cv2.inRange(hsv, np.array([35, 50, 50]), np.array([85, 255, 255]))
fg = cv2.bitwise_and(img, img, mask=cv2.bitwise_not(mask))

cv2.imshow("Background Mask", mask)
cv2.imshow("Foreground", fg)
cv2.waitKey(0)
cv2.destroyAllWindows()