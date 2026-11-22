# AI Painter

Real-time touchless virtual drawing application powered by **OpenCV**, **MediaPipe Hands**, and **Streamlit WebRTC**. Track hand landmarks from a webcam feed to draw, switch colors, and erase strokes in mid-air.

## System Block Diagram

```mermaid
flowchart TD
    A["Video Input (Webcam / WebRTC Frame)"] --> B["Preprocess Frame (Resize 1280x720 + Horizontal Flip)"]
    B --> C["Hand Detection (handTracingModue.handDetector / MediaPipe Hands)"]
    C --> D["Extract 21 Landmarks & Finger States (findPosition + fingersup)"]
    D --> E{"Gesture Mode"}
    E -- "Index + Middle Up" --> F["Selection Mode (Reset xp,yp + Toolbar Color / Eraser)"]
    E -- "Index Up Only" --> G["Drawing Mode (Draw Brush 25px or Eraser 100px on imgCanvas)"]
    F --> H["Canvas Blending (Gray -> Binary Inv Threshold -> Bitwise AND/OR)"]
    G --> H
    H --> I["Header Overlay (1280x131 Toolbar)"]
    I --> J["Output Frame (Streamlit WebRTC / OpenCV Window)"]
```

## Project Files

| File | Description |
| :--- | :--- |
| `app.py` | Streamlit + `streamlit-webrtc` browser application (`AIPainterProcessor`) with fallback header support |
| `AI_painter.py` | Standalone OpenCV desktop script using `cv2.VideoCapture(0)` and `cv2.imshow` |
| `handTracingModue.py` | Reusable `handDetector` class wrapping MediaPipe Hands (`findHands`, `findPosition`, `fingersup`, `findDistance`) |
| `requirements.txt` | Python dependencies for the web and vision pipeline |
| `.devcontainer/devcontainer.json` | Dev container configuration for running the Streamlit app on port `8501` |

## Gesture Controls

- **Drawing Mode (Index finger up, middle finger down):** Draws continuous strokes on the virtual canvas (`25px` brush thickness, `100px` eraser thickness).
- **Selection Mode (Index + middle fingers up):** Resets the active stroke anchor and lets you pick colors (purple, blue, green) or the eraser from the top toolbar (`y < 125`).

## Setup & Run

1. **Create and activate a Python 3.12 virtual environment:**
   ```bash
   python -m venv .venv
   # Windows:
   .venv\Scripts\activate
   # Linux/macOS:
   source .venv/bin/activate
   ```

2. **Install dependencies:**
   ```bash
   pip install -r requirements.txt
   ```
   > **Note:** On Python 3.12, use `mediapipe==0.10.21` (with `numpy<2` and `pandas<3`) so the legacy `mp.solutions.hands` API is available. For the desktop `AI_painter.py` window (`cv2.imshow`), install `opencv-python` instead of `opencv-python-headless`.

3. **Run the Streamlit Web App:**
   ```bash
   streamlit run app.py
   ```

4. **Or run the OpenCV Desktop Script** (requires an `AI_painter/` folder containing toolbar header images):
   ```bash
   python AI_painter.py
   ```
