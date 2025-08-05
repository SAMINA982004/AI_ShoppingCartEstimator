import cv2
import pandas as pd
from ultralytics import YOLO

# Load pretrained YOLOv8 model
model = YOLO("yolov8n.pt")

# Load product-price database
product_db = pd.read_csv("products.csv")

def get_price(item_name):
    row = product_db[product_db['product_name'].str.lower() == item_name.lower()]
    if not row.empty:
        return float(row.iloc[0]['price'])
    else:
        return 0.0

def main():
    cap = cv2.VideoCapture(0)
    if not cap.isOpened():
        print("Error: Cannot open webcam")
        return

    detected_items = []
    total = 0.0

    while True:
        ret, frame = cap.read()
        if not ret:
            break

        results = model(frame)
        boxes = results[0].boxes
        detected_items.clear()
        total = 0.0

        for box in boxes:
            cls = int(box.cls[0])
            label = results[0].names[cls]

            if label not in detected_items:
                price = get_price(label)
                total += price
                detected_items.append(label)
                xyxy = box.xyxy[0].tolist()
                cv2.rectangle(frame, (int(xyxy[0]), int(xyxy[1])), (int(xyxy[2]), int(xyxy[3])), (0,255,0), 2)
                cv2.putText(frame, f"{label} ${price:.2f}", (int(xyxy[0]), int(xyxy[1]-10)),
                            cv2.FONT_HERSHEY_SIMPLEX, 0.6, (0,255,0), 2)

        cv2.putText(frame, f"Total: ${total:.2f}", (10, 30),
                    cv2.FONT_HERSHEY_SIMPLEX, 1, (0, 255, 0), 2)

        cv2.imshow("AI Shopping Cart Estimator", frame)

        if cv2.waitKey(1) & 0xFF == ord('q'):
            break

    cap.release()
    cv2.destroyAllWindows()

if __name__ == "__main__":
    main()
