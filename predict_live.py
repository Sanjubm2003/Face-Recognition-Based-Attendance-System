import cv2

cascade=cv2.CascadeClassifier("haarcascade_frontalface_default.xml")

recog=cv2.face.LBPHFaceRecognizer_create()#to cfreate object
recog.read("facemodel.yml") # let us load the model

from apidemo import saveStudent

names={0:"Sanjay",1:"Mallikarjuna",2:"Kariyamma"}
cam=cv2.VideoCapture(0)

while True:
    flag,frame=cam.read()

    if flag:
        gray=cv2.cvtColor(frame,cv2.COLOR_BGR2GRAY)
        faces=cascade.detectMultiScale(gray,1.1,5)

        if len(faces)>0:
            x,y,w,h=faces[0]
            cv2.rectangle(frame,(x,y),(x+w,y+h),(0,255,0),2)

            roi=gray[y:y+h,x:x+w] #crop the face
            roi=cv2.resize(roi,(300,300))

            id,confi=recog.predict(roi)
            detected_name="Un-Know"

            if confi < 30:
                detected_name=names[id]
                saveStudent(detected_name)  #invoke api


                cv2.putText(
                    frame,
                    detected_name,        # Text
                    (50, 50),                # Position (x, y)
                    cv2.FONT_HERSHEY_SIMPLEX,  # Font
                    1.5,                       # Font size
                    (0, 255, 0),               # Color (Green in BGR)
                    3,                         # Thickness
                    cv2.LINE_AA                # Line type
                )


            print(f"Id:{id},Detected name: {confi}, detected Name :{detected_name}")

        cv2.imshow("Face Recognition",frame)
        k=cv2.waitKey(1)

        
    if k==ord('q'):
        break



cam.release()