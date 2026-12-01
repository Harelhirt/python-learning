import cv2
import random

WIDTH = 640
HEIGHT = 480
PADDLE_Y = 440                     # 🆕 NEW — how far down the paddle sits


def draw_ball(frame, x, y):
    cv2.circle(frame, (x, y), 20, (0, 255, 255), -1)


def move_ball(y):
    return y + 6


def new_ball_x():
    return random.randint(40, WIDTH - 40)


# 🆕 NEW (ready-made) — returns the x of the blue object, or -1 if there is none
def find_blue(frame):
    hsv = cv2.cvtColor(frame, cv2.COLOR_BGR2HSV)
    mask = cv2.inRange(hsv, (100, 150, 50), (130, 255, 255))
    m = cv2.moments(mask)
    if m["m00"] < 50000:
        return -1
    return int(m["m10"] / m["m00"])


# 🆕 NEW — draws the paddle
def draw_paddle(frame, x):
    cv2.rectangle(frame, (x - 50, PADDLE_Y), (x + 50, PADDLE_Y + 15), (255, 100, 0), -1)


camera = cv2.VideoCapture(0)

ball_x = new_ball_x()
ball_y = 0
paddle_x = 320                     # 🆕 NEW — paddle starts in the middle

while True:
    ok, frame = camera.read()
    if not ok:
        print("No camera picture. Is Zoom using the camera?")
        break

    frame = cv2.flip(frame, 1)
    frame = cv2.resize(frame, (WIDTH, HEIGHT))

    # 🆕 NEW — ask the camera where the blue object is
    found = find_blue(frame)
    if found != -1:
        paddle_x = found

    ball_y = move_ball(ball_y)
    if ball_y > HEIGHT:
        ball_x = new_ball_x()
        ball_y = 0

    draw_ball(frame, ball_x, ball_y)
    draw_paddle(frame, paddle_x)       # 🆕 NEW

    cv2.imshow("Catch Game", frame)

    if cv2.waitKey(1) == ord("q"):
        break

camera.release()
cv2.destroyAllWindows()
