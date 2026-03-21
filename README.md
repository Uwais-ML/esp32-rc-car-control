# 🚗 ESP32 RC Car Control System

This repository contains the **hardware-side implementation** of a WiFi-controlled RC car powered by an ESP32.

It integrates with an AI-based control system (voice + vision) and also supports direct control via mobile/web applications.

---

## 🔥 Features

- 📡 WiFi Access Point using ESP32  
- 🌐 HTTP-based command parsing (Web/Mobile control)  
- 🔌 Real-time command execution  
- ⚙️ Motor control (Forward, Backward, Left, Right, Stop)  
- 🚀 Speed control using PWM  
- 📏 Ultrasonic sensor for obstacle detection  
- 🛑 Automatic stop for collision prevention  
- ⚡ Power stability optimizations (brownout handling, soft-start)

---

## ⚙️ System Overview

The ESP32 acts as a **control server**, receiving commands and controlling motors accordingly.

### Command Flow:
Client (Python / Mobile App / Browser)  
→ WiFi (HTTP / Socket)  
→ ESP32  
→ Motor Driver  
→ RC Car Movement  

---

## 🎮 Supported Commands

| Command | Action |
|--------|--------|
| `/F` | Move Forward |
| `/B` | Move Backward |
| `/L` | Turn Left |
| `/R` | Turn Right |
| `/S` | Stop |

---

## 🚧 Obstacle Avoidance

- Uses ultrasonic sensor (HC-SR04)  
- Continuously measures distance  
- If object is closer than threshold:
  - Car stops automatically  
  - Prevents collisions  

---

## 🌐 Mobile & Web Control

- ESP32 runs a lightweight HTTP server  
- Parses incoming GET requests  
- Compatible with:
  - Mobile controller apps  
  - Browser-based controls  

---

## ⚡ Power & Stability

To ensure reliable performance:

- Reduced CPU frequency to minimize power spikes  
- Disabled brownout detector (to prevent resets)  
- Implemented soft-start motor control  

---

## 📦 Hardware Components
## 📦 Requirements

### 🔌 Hardware
- ESP32  
- Motor Driver (L298N or equivalent)  
- DC Motors  
- Ultrasonic Sensor (HC-SR04)  
- Battery Pack / Power Supply  
### 💻 Software / Environment
- MicroPython or Arduino IDE  
- ESP32 board support package installed
---

## ▶️ Setup Instructions

1. Open the code in MicroPython / Arduino IDE  
2. Connect hardware components  
3. Upload the code to ESP32  
4. Power the system  
5. Connect to WiFi network:
   SSID: ESP32_ROBOT Password: password123
6. Send commands via browser/app  

---

## 🔗 Software Integration

This hardware system works with the AI control software:

https://github.com/choudharyowais473/voice-controlled-rc-car

---

## 🚀 Future Improvements

- PWM-based dynamic speed control  
- Advanced obstacle avoidance (path planning)  
- Bluetooth fallback control  
- Camera integration for full autonomy  

---

## 🧩 System Role

This repository represents the **hardware control layer** of the RC car system.

It works in coordination with:
- AI-based software (voice + vision)
- External control interfaces (mobile/web)

Together, they form a complete robotics system.

## 👨‍💻 Author

Owais Choudhary  
Engineering Student | AI & Robotics Enthusiast
