import cv2

cap = cv2.VideoCapture(0)

if not cap.isOpened():
    print("Cannot open camera. Try changing the index to 1 or 2.")
    exit()

ret, frame = cap.read()
if not ret:
    print("Failed to capture image")
    cap.release()
    exit()

cv2.imshow("Test Camera", frame)
cv2.waitKey(0)
cv2.destroyAllWindows()

cap.release()
