import cv2
import numpy as np
import mediapipe as mp
import time
import handTracingModue as htm
import os

#######################
brushThickness = 25
eraserThickness = 100
########################

folderpath = "AI_painter"
myList = os.listdir(folderpath)
print(myList)
overlaylist = []
for impath in myList:
    image = cv2.imread(f'{folderpath}/{impath}')
    if image is not None:                      #  avoid None images
        overlaylist.append(image)

# print(len(overlaylist))
header = overlaylist[0]                        # start with first header safely
drawColor = (255, 0, 255)                     # default draw color

cap = cv2.VideoCapture(0)
cap.set(3, 1280)
cap.set(4, 720)
detector = htm.handDetector()
imgCanvas = np.zeros((720, 1280, 3), np.uint8)

xp, yp = 0, 0                                 #  keep outside loop so it persists

while True:
