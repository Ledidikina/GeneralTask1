import requests  # Для HTTP-запросов
#import time      # Для функции sleep
from datetime import datetime, date, timezone
from pprint import pprint
import filetype
import os
from pathlib import Path
import json

def detect_extension(data: bytes) -> str | None:
  kind = filetype.guess(data)
  return kind.extension if kind else None

#################################################################################
# 1. СКАЧИВАЕМ ФАЙЛ С КОТИКОМ ВО ВРЕМЕННЫЙ ФАЙЛ
#################################################################################
text = "hello1"
text = input("Введите текст для картинки: ")

URL_cats = 'https://cataas.com/cat/says/' + text
response = requests.get(URL_cats)
#print(response)

data = response.content
ext = detect_extension(data)
now = str(datetime.now())
now = now.replace(" ", "").replace("-", "").replace(":", "")[:14]

filename = "temp" + now + "." + ext
filename = text + "_" + now + "." + ext

with open(filename, "wb") as f:
    f.write(data)

#################################################################################
# 2. СОЗДАЕМ ПАПКУ НА ЯНДЕКС ДИСКЕ
#################################################################################
TOKEN = "y0__wgBEP30r60IGNuWAyD44pyiGocoTTk6mnKDZSolte1FJuNxOAif"
URL_Ya_disk = "https://cloud-api.yandex.net/v1/disk/resources"
path = "disk:/" + "AIE-9"

headers = {
    "Authorization": f"OAuth {TOKEN}",
}
params = {
    "path": path,  # или просто "новая_папка" для корня диска
}

response = requests.put(URL_Ya_disk, headers=headers, params=params)
#response.raise_for_status() 
# if response.status_code == 201:
#     print("Папка успешно создана")
# elif response.status_code == 409:
#     print("Папка уже существует или не найден родительский каталог")
# else:
#     print(f"Ошибка: {response.status_code}", response.json())

#################################################################################
# 3. СОХРАНЯЕМ ФАЙЛ КОТИКА В ПАПКУ НА Я.ДИСК
#################################################################################
URL = "https://cloud-api.yandex.net/v1/disk/resources/upload"

filepath = path + "/" + filename
params = {
    "path": filepath,  
    "overwrite": "true",
}
resp1 = requests.get(URL, headers=headers, params=params)
resp1.raise_for_status()
data = resp1.json()
href = data["href"]
#pprint(href)


with open(filename, "rb") as f:
    resp2 = requests.put(href, files={"file": f})

resp2.raise_for_status()
print("Файл успешно загружен!")

# 3.1 УДАЛЯЕМ ВРЕМЕННЫЙ ФАЙЛ
current_dir = os.getcwd()
print(current_dir + "/" + filename)
if os.path.exists(current_dir + "/" +filename):
  os.remove(filename)

#################################################################################
# 4. ПОЛУЧАЕМ ИНФУ О СОХРАНЕННОМ ФАЙЛЕ И СОХРАНЯЕМ В JSON
#################################################################################
response = requests.get(URL_Ya_disk, headers=headers, params=params)
d = response.json()
size = d["size"]
size_kb = int(size/1024)

info = {
    "filename": filename,
    "size": size,
    "size_kb": str(size_kb) + " kb",
}

with open("info.json", "w", encoding="utf-8") as f:
    json.dump(info, f, ensure_ascii=False, indent=4)