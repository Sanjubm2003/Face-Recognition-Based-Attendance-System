from os import listdir
import cv2
import numpy as np

recog=cv2.face.LBPHFaceRecognizer_create()#to cfreate object



root_dir="./dataset"

features=[]
labels=[]

i=0

for subfolder in listdir(root_dir):
    #print(subfolder)

    folder_path = f"{root_dir}/{subfolder}"
    print(f"------{folder_path}-----")

    for file in listdir(folder_path):

        file_path=f"{folder_path}/{file}"
        #print(file_path)
        
        image = cv2.imread(file_path,0)
        #cv2.imshow("demo",image)
        #cv2.waitKey()
        print(image)

        features.append(image)
        labels.append(i)
    
    i=i+1
# print(f"Features :{features}")
# print(f'Labels: {labels}')

recog.train(features,np.array(labels)) # we are traing the model

recog.save("facemodel.yml")