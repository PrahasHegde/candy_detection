#pip install ultralytics opencv-python torch torchvision torchaudio
from ultralytics import YOLO
import cv2
import torch

def detect_objects(model_path):
    model = YOLO(model_path)
    cap = cv2.VideoCapture(0)
    
    if not cap.isOpened():
        print("Error: Could not open webcam.")
        return
    
    while True:
        ret, frame = cap.read()
        if not ret:
            break
        
        results = model.track(frame, persist=True)
        for result in results:
            for box in result.boxes:
                x1, y1, x2, y2 = box.xyxy[0].tolist()
                conf = box.conf[0].item()
                cls = int(box.cls[0].item())
                track_id = int(box.id[0].item()) if box.id is not None else -1
                class_name = model.names.get(cls, "Unknown")
                label = f"ID: {track_id}, Class: {class_name}, Conf: {conf:.2f}"
                cv2.rectangle(frame, (int(x1), int(y1)), (int(x2), int(y2)), (0, 255, 0), 2)
                cv2.putText(frame, label, (int(x1), int(y1) - 10), cv2.FONT_HERSHEY_SIMPLEX, 0.5, (0, 255, 0), 2)
        
        cv2.imshow("YOLO Tracking", frame)
        if cv2.waitKey(1) & 0xFF == ord('q'):
            break
    
    cap.release()
    cv2.destroyAllWindows()

def train_yolo(data_yaml, model_path='yolov8n.pt', epochs=100, imgsz=640):
    model = YOLO(model_path)
    model.train(data=data_yaml, epochs=epochs, imgsz=imgsz)

if __name__ == "__main__":
    mode = input("Choose mode (detect/train): ")
    if mode == "detect":
        detect_objects('yolov8n.pt')
    elif mode == "train":
        yaml_path = 'candy.yaml'  # Use relative path
        train_yolo(yaml_path, epochs=100)