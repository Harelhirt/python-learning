import cv2
import random

WIDTH = 640
HEIGHT = 480
PADDLE_Y = 440


def draw_ball(frame, x, y):
    cv2.circle(frame, (x, y), 20, (0, 255, 255), -1)


def move_ball(y, speed):               # 🆕 CHANGED — speed is now a parameter
    return y + speed


def new_ball_x():
    return random.randint(40, WIDTH - 40)


def find_blue(frame):
    hsv = cv2.cvtColor(frame, cv2.COLOR_BGR2HSV)
    mask = cv2.inRange(hsv, (100, 150, 50), (130, 255, 255))
    m = cv2.moments(mask)
    if m["m00"] < 50000:
        return -1
    return int(m["m10"] / m["m00"])


def draw_paddle(frame, x):
    cv2.rectangle(frame, (x - 10, PADDLE_Y), (x + 10, PADDLE_Y + 5), (255, 100, 0), -1)


def is_caught(ball_x, ball_y, paddle_x):
    close_across = abs(ball_x - paddle_x) < 60
    low_enough = ball_y > PADDLE_Y - 20
    return close_across and low_enough


def draw_score(frame, score, lives):   # 🆕 CHANGED — also shows lives
    cv2.putText(frame, "Score: " + str(score), (10, 35),
                cv2.FONT_HERSHEY_SIMPLEX, 1, (255, 255, 255), 2)
    cv2.putText(frame, "Lives: " + str(lives), (480, 35),
                cv2.FONT_HERSHEY_SIMPLEX, 1, (255, 255, 255), 2)


# 🆕 NEW — returns how fast the ball should fall
def get_speed(score):
    return 6 + score // 3


camera = cv2.VideoCapture(0)

ball_x = new_ball_x()
ball_y = 0
paddle_x = 320
score = 0
lives = 5                             # 🆕 NEW
speed = 1
while True:
    speed = speed + 0.0001
    ok, frame = camera.read()
    if not ok:
        print("No camera picture. Is Zoom using the camera?")
        break

    frame = cv2.flip(frame, 1)
    frame = cv2.resize(frame, (WIDTH, HEIGHT))

    found = find_blue(frame)
    if found != -1:
        paddle_x = found

    ball_y = move_ball(ball_y, get_speed(int(score+speed)))   # 🆕 CHANGED

    if is_caught(ball_x, ball_y, paddle_x):
        score = score + 1
        ball_x = new_ball_x()
        ball_y = 0
    elif ball_y > HEIGHT:
        lives = lives - 1              # 🆕 NEW — a miss costs a life
        ball_x = new_ball_x()
        ball_y = 0

    draw_ball(frame, ball_x, ball_y)
    draw_paddle(frame, paddle_x)
    draw_score(frame, score, lives)    # 🆕 CHANGED

    cv2.imshow("Catch Game", frame)

    # 🆕 NEW — no lives left? game over
    if lives == 0:
        break

    if cv2.waitKey(1) == ord("q"):
        break

camera.release()
cv2.destroyAllWindows()
print("Game over! Your score:", score)  # 🆕 NEW
