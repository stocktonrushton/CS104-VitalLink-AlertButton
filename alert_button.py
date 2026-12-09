
import os
from dotenv import load_dotenv

load_dotenv()  

BOT_TOKEN = os.getenv("9125028645:AAHqFad3PyQXJZYFkmjg4U7nv88wENVuUmw")
CHAT_ID = os.getenv("9171069203")

import time

import requests
import RPi.GPIO as GPIO


BOT_TOKEN = "9125028645:AAHqFad3PyQXJZYFkmjg4U7nv88wENVuUmw"
CHAT_ID = "9171069203"
BUTTON_PIN = 7

GPIO.setmode(GPIO.BOARD)
GPIO.setup(BUTTON_PIN, GPIO.IN, pull_up_down=GPIO.PUD_DOWN)


def send_telegram(message):
    url = f"https://api.telegram.org/bot{BOT_TOKEN}/sendMessage"
    try:
        r = requests.post(url, data={"chat_id": CHAT_ID, "text": message}, timeout=5)
        if not r.ok:
            print("Telegram returned an error:", r.status_code, r.text)
    except requests.RequestException as e:
        print("Could not send Telegram message:", e)


print("Alert button monitoring system is now active. Press Ctrl+C to stop.")

button_pressed = False
try:
    while True:
        if GPIO.input(BUTTON_PIN) == GPIO.HIGH and not button_pressed:
            print("Someone pressed the alert button!")
            send_telegram("🚨 Someone pressed the alert button!")
            button_pressed = True
        elif GPIO.input(BUTTON_PIN) == GPIO.LOW:
            button_pressed = False
        time.sleep(0.1)
except KeyboardInterrupt:
    print("\nMonitoring stopped.")
finally:
    GPIO.cleanup()
