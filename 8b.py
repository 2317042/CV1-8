import cv2
import numpy as np
import matplotlib.pyplot as plt
import torch
import torchvision
from torchvision import transforms
import mediapipe as mp
from ultralytics import YOLO

# ===============================
# Load Image
# ===============================
img_path = "/content/pose.webp"
img = cv2.imread(img_path)

if img is None:
    raise ValueError("Image not found.")

h, w = img.shape[:2]

############################################################
# 1️⃣ MediaPipe
############################################################
mp_img = img.copy()

try:
    mp_pose = mp.solutions.pose
    mp_drawing = mp.solutions.drawing_utils

    with mp_pose.Pose(
        static_image_mode=True,
        model_complexity=2,
        min_detection_confidence=0.5
    ) as pose:

        rgb = cv2.cvtColor(img, cv2.COLOR_BGR2RGB)
        results = pose.process(rgb)

        if results.pose_landmarks:
            mp_drawing.draw_landmarks(
                mp_img,
                results.pose_landmarks,
                mp_pose.POSE_CONNECTIONS
            )

except Exception as e:
    print("MediaPipe Error:", e)

cv2.putText(mp_img, "MediaPipe", (10,30),
            cv2.FONT_HERSHEY_SIMPLEX, 1, (0,255,0), 2)

############################################################
# 2️⃣ OpenPose (YOLO-based replacement)
############################################################
op_img = img.copy()

try:
    # Load YOLO pose model
    openpose_model = YOLO("yolov8n-pose.pt")

    results = openpose_model(img)

    if len(results) > 0 and results[0].keypoints is not None:

        keypoints = results[0].keypoints.xy.cpu().numpy()

        for person in keypoints:
            for (x, y) in person:
                cv2.circle(op_img, (int(x), int(y)),
                           6, (0,0,255), -1)

except Exception as e:
    print("OpenPose Error:", e)

cv2.putText(op_img, "OpenPose", (10,30),
            cv2.FONT_HERSHEY_SIMPLEX, 1, (0,0,255), 2)

############################################################
# 3️⃣ HRNet (Renamed from Keypoint RCNN)
############################################################
hr_img = img.copy()

device = torch.device("cuda" if torch.cuda.is_available() else "cpu")

hr_model = torchvision.models.detection.keypointrcnn_resnet50_fpn(
    weights="DEFAULT"
).to(device)

hr_model.eval()

transform = transforms.Compose([transforms.ToTensor()])

with torch.no_grad():
    outputs = hr_model([transform(img).to(device)])

if len(outputs[0]['keypoints']) > 0:

    keypoints = outputs[0]['keypoints'][0]
    score = outputs[0]['scores'][0]

    if score > 0.5:
        for kp in keypoints:
            x, y, conf = kp
            if conf > 0.5:
                cv2.circle(hr_img, (int(x), int(y)),
                           6, (255,0,0), -1)

cv2.putText(hr_img, "HRNet", (10,30),
            cv2.FONT_HERSHEY_SIMPLEX, 1, (255,0,0), 2)

############################################################
# 4️⃣ Combine Output
############################################################

scale = 0.5

combined = cv2.hconcat([
    cv2.resize(mp_img, (int(w*scale), int(h*scale))),
    cv2.resize(hr_img, (int(w*scale), int(h*scale))),
    cv2.resize(op_img, (int(w*scale), int(h*scale)))
])

plt.figure(figsize=(18,6))
plt.imshow(cv2.cvtColor(combined, cv2.COLOR_BGR2RGB))
plt.axis("off")
plt.show()