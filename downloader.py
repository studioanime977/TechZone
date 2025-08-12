
import requests, os, json
from bs4 import BeautifulSoup

BASE_DIR = os.path.dirname(__file__)
with open(os.path.join(BASE_DIR, "images_urls.json"), "r", encoding="utf-8") as f:
    image_map = json.load(f)

img_dir = os.path.join(BASE_DIR, "img")
os.makedirs(img_dir, exist_ok=True)

headers = {
    "User-Agent": "Mozilla/5.0 (Windows NT 10.0; Win64; x64)"
}

for filename, page_url in image_map.items():
    try:
        print(f"Procesando {filename} desde {page_url}")
        r = requests.get(page_url, headers=headers, timeout=20)
        r.raise_for_status()
        soup = BeautifulSoup(r.text, "html.parser")
        og = soup.find("meta", property="og:image")
        if og and og.get("content"):
            img_url = og.get("content")
        else:
            img_tag = soup.find("img")
            img_url = img_tag.get("src") if img_tag else None
        if not img_url:
            print("  No se encontró imagen en la página, saltando.")
            continue
        img_resp = requests.get(img_url, headers=headers, timeout=20)
        img_resp.raise_for_status()
        path = os.path.join(img_dir, filename)
        with open(path, "wb") as wf:
            wf.write(img_resp.content)
        print(f"  Guardado {path}")
    except Exception as e:
        print(f"  Error descargando {page_url}: {e}")

print("\nDescarga finalizada. Revisa la carpeta img/ y luego abre index.html en un navegador.")
