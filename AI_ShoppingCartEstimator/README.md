# 🛒 AI Shopping Cart Estimator

This is a simple computer vision-based project that uses a webcam and a YOLOv8 model to detect objects and calculate the total price from a predefined product list.

## 📦 Features

- Real-time object detection using webcam.
- Automatically calculates total price based on visible items.
- Uses YOLOv8 from Ultralytics.
- Easy to extend and customize.

## 🛠️ Requirements

- Python 3.8+
- OpenCV
- Ultralytics
- Pandas

## 🚀 How to Run

### 1. Clone the Repository

```bash
git clone https://github.com/SAMINA982004/AI_ShoppingCartEstimator.git
cd AI_ShoppingCartEstimator
```

### 2. Create Virtual Environment (optional but recommended)

```bash
python -m venv venv
# Activate:
# On Windows:
venv\Scripts\activate
# On macOS/Linux:
source venv/bin/activate
```

### 3. Install Dependencies

```bash
pip install -r requirements.txt
```

### 4. Run the Script

```bash
python shopping_cart_estimator.py
```

## 📝 Sample `products.csv`

```csv
product_name,price
bottle,1.50
banana,0.75
apple,0.60
cup,1.25
```

## 🤖 Model

This project uses the YOLOv8n pretrained model. You can also fine-tune it for your own custom products.

## 📜 License

MIT License
