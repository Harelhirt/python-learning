import cv2

def negative(frame):
    return 255 - frame


camera = cv2.VideoCapture(0)

while True:
    ok, frame = camera.read()
    if not ok:
        print("No camera picture. Stop your Zoom video first!")
        break
    frame = cv2.flip(frame, 1)

    result = negative(frame)
    cv2.imshow("Negative", result)

    if cv2.waitKey(1) == ord("q"):
        break

camera.release()
cv2.destroyAllWindows()
