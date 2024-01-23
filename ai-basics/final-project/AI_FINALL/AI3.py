import cv2 

camera = cv2.VideoCapture(0) 

while True: 
    cam , frame = camera.read()
    cv2.imshow("windowname",frame)
    if cv2.waitKey(1) & 0xff == ord("e"):
        break

