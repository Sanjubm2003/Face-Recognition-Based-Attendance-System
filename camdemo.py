import cv2
cam = cv2.VideoCapture(0)
flag,frame=cam.read()
if flag==True:
    cv2.imshow("Demo",frame)
    cv2.imwrite("myimage.jpg",frame)
    cv2.waitKey()
cam.release()
