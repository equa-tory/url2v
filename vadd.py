from dotenv import load_dotenv
import os
import sys

# путь к папке с exe или скриптом
if getattr(sys, 'frozen', False):
    base_path = os.path.dirname(sys.executable)  # путь к exe
else:
    base_path = os.path.dirname(os.path.abspath(__file__))  # путь к скрипту

dotenv_path = os.path.join(base_path, ".env")
load_dotenv(dotenv_path)  # теперь load_dotenv видит .env рядом с exe

DB_PATH = os.getenv("DB_PATH")
ROW_ID = int(os.getenv("ROW_ID"))
V2RAYN_EXE = os.getenv("V2RAYN_EXE")
TARGET_DOMAIN = os.getenv("TARGET_DOMAIN")
REFRESH_COUNT = int(os.getenv("REFRESH_COUNT"))






import pyautogui
import time

time.sleep(0.2)
pyautogui.hotkey("ctrl", "l")
time.sleep(0.1)
pyautogui.hotkey("ctrl", "c")
time.sleep(0.1)




import sqlite3
import json
import pyperclip
from urllib.parse import urlparse

#DB_PATH = r"D:\Programs_D\v2rayN-windows-64\guiConfigs\guiNDB.db"
#ROW_ID = 5478614362507934429
#ROW_ID = 4737289652697104146

def get_root_domain(host):
    parts = host.split(".")
    if len(parts) >= 2:
        return ".".join(parts[-2:])
    return host

# URL из буфера
url = pyperclip.paste().strip()
parsed = urlparse(url)
host = parsed.hostname

if not host:
    raise ValueError("В буфере не URL")

domain = get_root_domain(host)
print(f"Добавляем домен: {domain}")

conn = sqlite3.connect(DB_PATH)
cur = conn.cursor()

cur.execute(
    "SELECT RuleSet FROM RoutingItem WHERE id = ?",
    (ROW_ID,)
)
row = cur.fetchone()
if not row:
    raise ValueError("RuleSet не найден")

rules = json.loads(row[0])

# Ищем правило с chatgpt.com
target = None
for rule in rules:
    if rule.get("Domain") == [TARGET_DOMAIN] or TARGET_DOMAIN in rule.get("Domain", []):
        target = rule
        break

if not target:
    raise ValueError("Правило с chatgpt.com не найдено")

if domain not in target["Domain"]:
    target["Domain"].append(domain)
    print("Домен добавлен")
else:
    print("Домен уже есть")

cur.execute(
    "UPDATE RoutingItem SET RuleSet = ? WHERE id = ?",
    (json.dumps(rules, ensure_ascii=False), ROW_ID)
)

conn.commit()
conn.close()
print("Готово")












import subprocess
import time
import psutil

#V2RAYN_EXE = r"D:\Programs_D\v2rayN-windows-64\v2rayN.exe"

# убиваем процесс
subprocess.run(
    ["taskkill", "/F", "/IM", "v2rayN.exe"],
    stdout=subprocess.DEVNULL,
    stderr=subprocess.DEVNULL
)

time.sleep(1)

# запускаем снова
subprocess.Popen(V2RAYN_EXE)


# ждём, пока процесс v2rayN реально запустится
for _ in range(20):  # максимум 20*0.5 = 10 секунд ожидания
    if any(p.name().lower() == "v2rayn.exe" for p in psutil.process_iter()):
        break
    time.sleep(0.5)

# теперь обновляем браузер несколько раз
for _ in range(REFRESH_COUNT):  # обновляем 3 раза
    pyautogui.hotkey("ctrl", "r")
    time.sleep(1)