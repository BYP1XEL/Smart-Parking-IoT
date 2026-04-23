#include <ESP8266WiFi.h>
#include <ESP8266HTTPClient.h>
#include <WiFiClient.h>

// Wi-Fi Bilgileri
const char* ssid = "WIFI_ADIN";
const char* password = "WIFI_SIFREN";

// ThingSpeak API Bilgileri (Bulut Dashboard)
const char* serverName = "http://api.thingspeak.com/update";
String apiKey = "SENIN_THINGSPEAK_API_ANAHTARIN";

void setup() {
  Serial.begin(115200);
  WiFi.begin(ssid, password);
  
  while(WiFi.status() != WL_CONNECTED) {
    delay(500);
  }
}

void loop() {
  // Python'dan gelen boş yer sayısını oku
  if (Serial.available() > 0) {
    String availableSpots = Serial.readStringUntil('\n');
    availableSpots.trim();

    // Veriyi Buluta Gönder
    if(WiFi.status() == WL_CONNECTED){
      WiFiClient client;
      HTTPClient http;
      
      String serverPath = serverName + "?api_key=" + apiKey + "&field1=" + availableSpots;
      
      http.begin(client, serverPath.c_str());
      int httpResponseCode = http.GET(); // Veriyi yolla
      
      http.end();
    }
  }
}