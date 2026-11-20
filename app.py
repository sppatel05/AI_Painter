import os
import cv2
import av
import numpy as np
import streamlit as st
from streamlit_webrtc import webrtc_streamer, VideoProcessorBase

import handTracingModue as htm  # your existing module

st.set_page_config(page_title="AI Painter – Webcam", page_icon="🎨")

st.title("AI Painter – Hand Gesture Drawing")
st.write("Raise your index finger to draw, use index+middle to change color / eraser.")

BRUSH_THICKNESS = 25
ERASER_THICKNESS = 100
CANVAS_W, CANVAS_H = 1280, 720


class AIPainterProcessor(VideoProcessorBase):
    def __init__(self):
        # --- Header / toolbar images ---
        folderpath = "AI_painter"
        self.overlaylist = []
        if os.path.isdir(folderpath):
            for impath in sorted(os.listdir(folderpath)):
                image = cv2.imread(os.path.join(folderpath, impath))
                if image is not None:
                    self.overlaylist.append(image)

        if self.overlaylist:
            self.header = self.overlaylist[0]
        else:
            # fallback blank header
            self.header = np.zeros((131, CANVAS_W, 3), np.uint8)

        # --- Painter state ---
        self.drawColor = (255, 0, 255)  # default purple
        self.brushThickness = BRUSH_THICKNESS
        self.eraserThickness = ERASER_THICKNESS

        self.detector = htm.handDetector()
        self.imgCanvas = np.zeros((CANVAS_H, CANVAS_W, 3), np.uint8)

        self.xp, self.yp = 0, 0  # previous point

    def recv(self, frame: av.VideoFrame) -> av.VideoFrame:
