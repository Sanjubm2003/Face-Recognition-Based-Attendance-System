import cv2
import random


cascade=cv2.CascadeClassifier("haarcascade_frontalface_default.xml")
cam=cv2.VideoCapture(0)
while True:
    flag,frame=cam.read()
    
    if flag:
        gray=cv2.cvtColor(frame,cv2.COLOR_BGR2GRAY)
        faces=cascade.detectMultiScale(gray,1.3,5)
        #print(faces)
        for x,y,w,h in faces:
            cv2.rectangle(frame,(x,y),(x+w,y+h),(255,0,0),2)



        cv2.imshow("videodemo",frame)
        k=cv2.waitKey(1)

        if k==ord('s'):

            if len(faces)>0:
                x,y,w,h=faces[0] #first person

                roi=frame[y:y+h,x:x+w]#to crop face details
                roi=cv2.resize(roi,(300,300))#let us maintain standard size
                N=random.randint(1,100)

                file_path=f"./dataset/0/person{N}.jpg"
                cv2.imwrite(file_path,roi)


        if k==ord('q'):
            break
cam.release()
