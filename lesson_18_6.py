import cv2

def pixelate(frame, size):
    h, w = frame.shape[:2]
    small = cv2.resize(frame, (size, size))
    return cv2.resize(small, (w, h), interpolation=cv2.INTER_NEAREST)


camera = cv2.VideoCapture(0)

while True:
    ok, frame = camera.read()
    if not ok:
        print("No camera picture. Stop your Zoom video first!")
        break
    frame = cv2.flip(frame, 1)

    result = pixelate(frame, 32)
    cv2.imshow("Pixel art", result)

    if cv2.waitKey(1) == ord("q"):
        break

camera.release()
cv2.destroyAllWindows()
