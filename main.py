import cv2

cap =  cv2.VideoCapture(0)


if not cap.isOpened():
    print("Could not access webcam!")
    exit()

print("Webcam started! press q to exit")

while True:
    success,frame = cap.read()


    if not success:
        print("Failed to capture frame")
        break

    frame = cv2.flip(frame,1)
    cv2.imshow("Gesture garden",frame)

    if cv2.waitKey(1) & 0xFF == ord('q'):
        break


cap.release()
cv2.destroyAllWindows()