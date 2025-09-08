# print_text_direct.py
import win32print, win32ui
from datetime import datetime

PRINTER_NAME = "AS240-BT"  # หรือ "" ถ้าใช้ Default Printer

def print_text(store, user, price, timestamp=None):
    if not timestamp:
        timestamp = datetime.now().strftime("%Y-%m-%d %H:%M")

    # เปิด Printer DC
    hprinter = win32print.OpenPrinter(PRINTER_NAME if PRINTER_NAME else win32print.GetDefaultPrinter())
    printer_info = win32print.GetPrinter(hprinter, 2)
    pdc = win32ui.CreateDC()
    pdc.CreatePrinterDC(printer_info['pPrinterName'])

    pdc.StartDoc("Direct Text Label")
    pdc.StartPage()

    # ฟอนต์และระยะบรรทัด (จูนให้พอดีกับ 30x20 มม.)
    font = win32ui.CreateFont({
        "name": "Arial",
        "height": 22,   # ปรับใหญ่/เล็กได้
        "weight": 200,
    })
    pdc.SelectObject(font)

    # บรรทัดที่ต้องการ (ไม่มี run number)
    lines = [
        store,
        f"user : {user}",
        f"price : {price}",
        f"time : {timestamp}",
    ]

    x, y = 10, 40     # ตำแหน่งเริ่ม
    line_gap = 20     # ระยะห่างบรรทัด

    for line in lines:
        pdc.TextOut(x, y, line)
        y += line_gap

    pdc.EndPage()
    pdc.EndDoc()
    pdc.DeleteDC()

if __name__ == "__main__":
    print_text("HM DIYCrystals", "UM davae", "123")
    print("✅ ส่งข้อความไปที่เครื่องพิมพ์แล้ว")
