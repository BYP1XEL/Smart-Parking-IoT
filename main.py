import cv2
from ultralytics import YOLO
import serial
import time

# ESP8266 Bağlantısı (NodeMCU takılı portu yazın)
esp_port = 'COM4' 
baud_rate = 115200

try:
    ser = serial.Serial(esp_port, baud_rate, timeout=1)
    time.sleep(2)
except:
    ser = None
    print("Simülasyon modunda çalışıyor (ESP8266 bağlı değil).")

# YOLOv8 modelini yükle (Nano modeli hız için idealdir)
model = YOLO('yolov8n.pt')

# Otopark kapasitesi
TOTAL_PARKING_SPOTS = 50

cap = cv2.VideoCapture("parking_lot_video.mp4") # Test videosu veya kamera (0)

while cap.isOpened():
    ret, frame = cap.read()
    if not ret:
        break

    # YOLO ile sadece araçları (sınıf 2: car) tespit et
    results = model(frame, classes=[2], conf=0.5)
    
    # Tespit edilen araç sayısı
    detected_cars = len(results[0].boxes)
    
    # Boş yer hesapla
    available_spots = TOTAL_PARKING_SPOTS - detected_cars
    if available_spots < 0: available_spots = 0

    # Çizimleri ekrana yansıt
    annotated_frame = results[0].plot()
    
    cv2.putText(annotated_frame, f"Available Spots: {available_spots}", (20, 50), 
                cv2.FONT_HERSHEY_SIMPLEX, 1, (0, 255, 0), 3)

    # Veriyi ESP8266'ya gönder (Saniyede bir kez göndermek için)
    if ser:
        ser.write(f"{available_spots}\n".encode())

    cv2.imshow("IoT Smart Parking System", annotated_frame)

    if cv2.waitKey(1) & 0xFF == ord('q'):
        break

cap.release()
cv2.destroyAllWindows()
if ser:
    ser.close()