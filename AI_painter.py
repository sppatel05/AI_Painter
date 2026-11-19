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
    success, img = cap.read()
    if not success or img is None:            #  safety check right after read
        print("Failed to read from camera")
        break

    img = cv2.flip(img, 1)

    #  find the landmarks
    img = detector.findHands(img)
    lmList, bbox = detector.findPosition(img, draw=False)

    if len(lmList) != 0:
        # print(lmList)

        x1, y1 = lmList[8][1:]
        x2, y2 = lmList[12][1:]

        # check which fingers is up
        fingers = detector.fingersup()
        print(fingers)

        if fingers is not None:

            # Selection Mode – two fingers up
            if fingers[1] and fingers[2]:
                xp, yp = 0, 0                 #  reset when entering selection
                cv2.rectangle(img, (x1, y1 - 25), (x2, y2 + 25), (255, 0, 255), cv2.FILLED)
                print("selection Mode ")

                if y1 < 125:
                    if 250 < x1 < 450:
                        header = overlaylist[0]
                        drawColor = (255, 0, 255)
                    elif 550 < x1 < 750:
                        header = overlaylist[1]
                        drawColor = (255, 0, 0)
                    elif 800 < x1 < 950:
                        header = overlaylist[2]
                        drawColor = (0, 255, 0)
                    elif 1050 < x1 < 1200:
                        header = overlaylist[3]
                        drawColor = (0, 0, 0)  #  eraser color ONLY in this range

                    cv2.rectangle(img, (x1, y1 - 25), (x2, y2 + 25), drawColor, cv2.FILLED)

            #  Drawing Mode – index up, middle down
