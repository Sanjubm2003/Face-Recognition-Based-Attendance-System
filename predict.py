import cv2
import numpy as np

recog=cv2.face.LBPHFaceRecognizer_create()#to cfreate object
recog.read("facemodel.yml") # let us load the model

test_img=cv2.imread("./dataset/2/person2.jpg",0)

cv2.imshow("Project",test_img)
cv2.waitKey()

id,confi=recog.predict(test_img)

print(f"id :{id} conf :{confi}")

