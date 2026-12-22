import requests, json, logging, time

class YandexDiskClient:
    def __init__(self, token: str, base_url: str = "https://cloud-api.yandex.net/v1/disk/resources"):
        self.token = token
        self.base_url = base_url.rstrip("/")
        self.headers = {
            "Authorization": f"OAuth {self.token}",
        }

    def save_copy_image(self, CatsRef, path) -> dict:
        """Получить общую информацию о диске пользователя."""

        ref = 'https://cataas.com/cat/says/' + CatsRef
        params = {
            "path": path + "/" + CatsRef, 
            "url": ref, 
        }
        response = requests.post(self.base_url + "/upload", headers=self.headers, params=params)
        response.raise_for_status()
        logging.warning(f"Файл {text} успешно загружен") 

    
    def create_new_folder(self, path) -> dict:
        """Создать папку на Я диске"""

        params = {"path": path,}

        response = requests.put(f"{self.base_url}", headers=self.headers, params=params)

        if response.status_code == 201:
            logging.warning(f"Папка {path} успешно создана")    
        elif response.status_code == 409:
            logging.warning(f"Папка {path} уже существует или не найден родительский каталог")    
        else:
            logging.error(f"Ошибка: {response.status_code}", response.json())  
        

    def get_file_info(self, path) -> dict:
        """Создать папку на Я диске"""
        params = {"path": path,}
        response = requests.get(self.base_url, headers=self.headers, params=params)
        response.raise_for_status()
        d = response.json()

        info = {
            "filename": path,
            "size": d["size"],
            "size_kb": str(int(d["size"]/1024)) + " kb",
        }

        with open("info.json", "w", encoding="utf-8") as f:
            json.dump(info, f, ensure_ascii=False, indent=4)

        logging.warning(f"Файл json сохранен в каталог проекта") 
    

if __name__ == "__main__":
    TOKEN = input("Введите токен: ")
    client = YandexDiskClient(TOKEN)

    text = input("Введите текст для картинки: ")
    path = "disk:/" + "AIE-9"

    client.create_new_folder(path)
    client.save_copy_image(text, path)
    
    time.sleep(3) # Без задержки случается ошибка, видимо файл еще грузится, а мы уже пытаемся получить информацию о нем
    client.get_file_info(path+"/"+text)
