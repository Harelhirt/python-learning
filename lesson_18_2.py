import cv2

def blur(frame, amount):
    return cv2.GaussianBlur(frame, (amount, amount), 0)


camera = cv2.VideoCapture(0)

while True:
    ok, frame = camera.read()
    if not ok:
        print("No camera picture. Stop your Zoom video first!")
        break
    frame = cv2.flip(frame, 1)

    result = blur(frame, 31)
    cv2.imshow("Blur", result)

    if cv2.waitKey(1) == ord("q"):
        break

camera.release()
cv2.destroyAllWindows()
