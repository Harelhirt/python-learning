import cv2

def grey(frame):
    return cv2.cvtColor(frame, cv2.COLOR_BGR2GRAY)


camera = cv2.VideoCapture(0)

while True:
    ok, frame = camera.read()
    if not ok:
        print("No camera picture. Stop your Zoom video first!")
        break
    frame = cv2.flip(frame, 1)

    result = grey(frame)
    cv2.imshow("Grey", result)

    if cv2.waitKey(1) == ord("q"):
        break

camera.release()
cv2.destroyAllWindows()
