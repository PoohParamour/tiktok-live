📄 README.md
# TikTok Live Label Printer 🖨️

ระบบสำหรับดึงคอมเมนต์จาก TikTok Live และพิมพ์ออกสติ๊กเกอร์ด้วยเครื่องปริ้น Thermal (เช่น AS240-BT) แบบ **Real-time**

---

## 🚀 Features
- ดึงคอมเมนต์จาก TikTok Live ผ่าน [TikTokLive](https://github.com/TikTokLive) library
- พิมพ์ออกเครื่องปริ้น Thermal ผ่าน Windows GDI
- พิมพ์เฉพาะคอมเมนต์ที่มี **ตัวเลขล้วนเท่านั้น** (ไม่มีตัวอักษรหรือสัญลักษณ์พิเศษ)
- ข้อความในสติ๊กเกอร์ประกอบด้วย:
  - ชื่อร้าน
  - ชื่อผู้ใช้ (nickname)
  - ราคา/เลขที่คอมเมนต์
  - เวลา

---

## 📂 Project Structure


```
├─ print_text_direct.py # ฟังก์ชันพิมพ์ข้อความลง Thermal Printer
├─ tiktok_print.py # Main app: ดึงคอมเมนต์จาก TikTok และสั่งปริ้น
└─ tiktok_print.spec # ไฟล์สเปกจาก PyInstaller (สำหรับ build exe)
```

---

## ⚙️ Requirements
- Windows 10/11
- Python 3.10+
- เครื่องปริ้น Thermal ติดตั้งไดรเวอร์เรียบร้อย (เช่น AS240-BT)
- ไลบรารี Python:

```
pip install TikTokLive pywin32
```

---

## ▶️ การใช้งาน (Dev Mode)
1. เปิด Virtual Environment (เช่น `tik`)
 ```powershell
 .\tik\Scripts\activate
```

รันโปรแกรม:
```
python tiktok_print.py
```

เปิด Live บน TikTok ด้วย ID ที่ตั้งไว้ในโค้ด (TIKTOK_ID)

เมื่อมีคอมเมนต์:

123 → ปริ้นออกทันที

123abc, 59! → ไม่ปริ้น
## 🛠️ Build เป็น .exe

ใช้ PyInstaller
สร้างไฟล์ exe:
```
pyinstaller --onefile --noconsole tiktok_print.py
```

ไฟล์ที่ได้จะอยู่ในโฟลเดอร์:
```
dist/tiktok_print.exe
```
