import cv2

WIDTH = 640
HEIGHT = 480


def find_blue(frame):
    hsv = cv2.cvtColor(frame, cv2.COLOR_BGR2HSV)
    mask = cv2.inRange(hsv, (100, 150, 50), (130, 255, 255))
    m = cv2.moments(mask)
    if m["m00"] < 50000:
        return -1
    return int(m["m10"] / m["m00"])


def robot_command(x):
    if x == -1:
        return "SEARCH 🔍"
    elif x < 213:
        return "TURN LEFT ↖️"
    elif x > 426:
        return "TURN RIGHT ↗️"
    else:
        return "GO FORWARD ⬆️"


camera = cv2.VideoCapture(0)

while True:
    ok, frame = camera.read()
    if not ok:
        print("No camera picture. Is Zoom using the camera?")
        break

    frame = cv2.flip(frame, 1)
    frame = cv2.resize(frame, (WIDTH, HEIGHT))

    command = robot_command(find_blue(frame))
    cv2.putText(frame, command, (10, 40),
                cv2.FONT_HERSHEY_SIMPLEX, 1, (255, 255, 255), 2)

    cv2.imshow("Robot Eyes", frame)

    if cv2.waitKey(1) == ord("q"):
        break

camera.release()
cv2.destroyAllWindows()
