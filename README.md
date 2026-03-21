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

The system is designed with a modular architecture, separating hardware control from AI-based decision making.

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

Implements real-time safety override:

- Continuously monitors distance  
- Overrides incoming commands if obstacle is too close  
- Ensures collision-free operation  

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

## 🧠 Design Highlights

- Non-blocking sensor logic for real-time responsiveness  
- Lightweight HTTP parsing for low-latency control  
- Soft-start motor control to prevent voltage drops  
- Fault-tolerant behavior under unstable power conditions  

---

## 📦 Requirements

### 🔌 Hardware
- ESP32  
- Motor Driver (L298N or equivalent)  
- DC Motors  
- Ultrasonic Sensor (HC-SR04)  
- Battery Pack / Power Supply  

### 💻 Software / Environment
- MicroPython firmware installed on ESP32  
- Thonny / uPyCraft / any MicroPython uploader  

---

## ▶️ Setup Instructions

1. Flash MicroPython firmware onto ESP32  
2. Open the code using Thonny / uPyCraft  
3. Connect all hardware components  
4. Upload `main.py` to ESP32  
5. Power the system  
6. Connect to WiFi network:  
   SSID: **ESP32_ROBOT**  
   Password: **password123**  
7. Send commands via browser or mobile app  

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

---

## 👨‍💻 Author

Owais Choudhary  
Engineering Student | AI, Robotics & Embedded Systems Enthusiast
