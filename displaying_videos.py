import cv2

video_capture = cv2.VideoCapture("assets/green.mp4")

#checking if the video loaded succsessfully
if not video_capture.isOpened():
    print("The file you are trying to open is not avaliable")
    exit()

while True:
    status,frame = video_capture.read()
    if status == False:
        print("The video has ended")
        break
    cv2.imshow("video",frame)
    
    #exiting the video if "q" is presssed
    if cv2.waitKey(25) & 0xFF == ord("q"):
        print("You have ended the video")
        break

video_capture.release()

cv2.destroyAllWindows()