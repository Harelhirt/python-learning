import cv2

def heat_vision(frame):
    grey = cv2.cvtColor(frame, cv2.COLOR_BGR2GRAY)
    return cv2.applyColorMap(grey, cv2.COLORMAP_JET)


camera = cv2.VideoCapture(0)

while True:
    ok, frame = camera.read()
    if not ok:
        print("No camera picture. Stop your Zoom video first!")
        break
    frame = cv2.flip(frame, 1)

    result = heat_vision(frame)
    cv2.imshow("Heat vision", result)

    if cv2.waitKey(1) == ord("q"):
        break

camera.release()
cv2.destroyAllWindows()
