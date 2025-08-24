import time, cv2
from djitellopy import Tello
from threading import Thread

tello = Tello()

tello.connect()
power = tello.get_battery()
print('Power Level =', power, '%')

keepRecording = True
tello.streamon()
tello.enable_mission_pads()
tello.set_mission_pad_detection_direction(2)

frame_read = tello.get_frame_read()

def videoRecorder():
    # create a VideoWrite object, recoring to ./video.avi
    # 创建一个VideoWrite对象，存储画面至./video.avi
    height, width, _ = frame_read.frame.shape
    video = cv2.VideoWriter('video.avi', cv2.VideoWriter_fourcc(*'XVID'), 30, (width, height))

    while keepRecording:
        video.write(frame_read.frame)
        time.sleep(1 / 30)

    video.release()

# we need to run the recorder in a seperate thread, otherwise blocking options
#  would prevent frames from getting added to the video

recorder = Thread(target=videoRecorder)
recorder.start()

tello.takeoff()

pad = tello.get_mission_pad_id()
start = time.time()

while pad != 1:
    if pad == 4:
        tello.move_up(40)
        tello.rotate_clockwise(90)

    elif pad == 8:
        tello.move_right(60)
        tello.move_left(60)

    pad = tello.get_mission_pad_id()




tello.disable_mission_pads()
tello.land()

keepRecording = False
recorder.join()

tello.end()


