import requests
from bs4 import BeautifulSoup
import json
import time
import random
from typing import List, Dict

class AmazonWatchesScraper:
    def __init__(self):
        self.headers = {
            'User-Agent': 'Mozilla/5.0 (Windows NT 10.0; Win64; x64) AppleWebKit/537.36 (KHTML, like Gecko) Chrome/91.0.4472.124 Safari/537.36',
            'Accept-Language': 'es-ES,es;q=0.9,en;q=0.8',
            'Accept-Encoding': 'gzip, deflate, br',
            'Accept': 'text/html,application/xhtml+xml,application/xml;q=0.9,image/webp,*/*;q=0.8',
            'Connection': 'keep-alive',
        }
        self.base_url = "https://www.amazon.com"
        self.watches = []

    def get_price_value(self, price_text: str) -> float:
        """Extrae el valor numérico del precio"""
        try:
            # Elimina símbolos de moneda y comas
            price_clean = price_text.replace('$', '').replace(',', '').strip()
            # Intenta convertir a float
            return float(price_clean)
        except:
            return 0.0

    def scrape_watches(self, max_pages: int = 5) -> List[Dict]:
        """Scraping de relojes de hombres menores a $100"""
        print("Iniciando scraping de relojes de Amazon...")

        for page in range(1, max_pages + 1):
            print(f"\nScraping página {page}...")

            # URL de búsqueda para relojes de hombres
            search_url = f"{self.base_url}/s?k=men+watches&page={page}"

            try:
                response = requests.get(search_url, headers=self.headers, timeout=10)
                response.raise_for_status()

                soup = BeautifulSoup(response.content, 'html.parser')

                # Buscar todos los productos en la página
                products = soup.find_all('div', {'data-component-type': 's-search-result'})

                print(f"Encontrados {len(products)} productos en esta página")

                for product in products:
                    try:
                        watch_data = self.extract_watch_info(product)

                        if watch_data and watch_data['price'] > 0 and watch_data['price'] < 100:
                            self.watches.append(watch_data)
                            print(f"✓ Agregado: {watch_data['name'][:50]}... - ${watch_data['price']}")

                    except Exception as e:
                        continue

                # Pausa entre páginas para evitar bloqueos
                time.sleep(random.uniform(2, 4))

            except Exception as e:
                print(f"Error en página {page}: {str(e)}")
                continue

        print(f"\n{'='*60}")
        print(f"Total de relojes encontrados (< $100): {len(self.watches)}")
        print(f"{'='*60}")

        return self.watches

    def extract_watch_info(self, product) -> Dict:
        """Extrae información de un producto específico"""
        watch_info = {
            'name': '',
            'price': 0.0,
            'brand': '',
            'url': '',
            'image': '',
            'rating': '',
            'reviews_count': ''
        }

        # Nombre del producto - buscar en h2 primero
        name_elem = product.find('h2')
        if name_elem:
            # Buscar el span dentro del h2
            span_elem = name_elem.find('span')
            if span_elem:
                watch_info['name'] = span_elem.get_text(strip=True)
            else:
                watch_info['name'] = name_elem.get_text(strip=True)

        # Imagen del producto
        img_elem = product.find('img', {'class': 's-image'})
        if img_elem:
            # Intentar obtener la imagen de src primero
            if img_elem.get('src'):
                watch_info['image'] = img_elem.get('src')
            # Si no hay src, intentar con data-image-latency-src
            elif img_elem.get('data-image-latency-src'):
                watch_info['image'] = img_elem.get('data-image-latency-src')

        # Precio
        price_whole = product.find('span', {'class': 'a-price-whole'})
        price_fraction = product.find('span', {'class': 'a-price-fraction'})

        if price_whole:
            price_text = price_whole.get_text(strip=True)
            if price_fraction:
                price_text += price_fraction.get_text(strip=True)
            watch_info['price'] = self.get_price_value(price_text)

        # Marca (intentar extraer del título)
        if watch_info['name']:
            # La marca suele estar al inicio del nombre
            parts = watch_info['name'].split()
            if len(parts) > 0:
                watch_info['brand'] = parts[0]

        # URL del producto
        link_elem = product.find('a', {'class': 'a-link-normal s-no-outline'})
        if not link_elem:
            link_elem = product.find('a', {'class': 'a-link-normal'})

        if link_elem and link_elem.get('href'):
            href = link_elem.get('href')
            if href.startswith('/'):
                watch_info['url'] = self.base_url + href
            else:
                watch_info['url'] = href

        # Rating
        rating_elem = product.find('span', {'class': 'a-icon-alt'})
        if rating_elem:
            watch_info['rating'] = rating_elem.get_text(strip=True)

        # Número de reseñas
        reviews_elem = product.find('span', {'class': 'a-size-base'})
        if reviews_elem:
            watch_info['reviews_count'] = reviews_elem.get_text(strip=True)

        return watch_info

    def save_to_json(self, filename: str = 'watches_data.json'):
        """Guarda los datos en un archivo JSON"""
        try:
            with open(filename, 'w', encoding='utf-8') as f:
                json.dump(self.watches, f, ensure_ascii=False, indent=2)
            print(f"\n✓ Datos guardados exitosamente en {filename}")
            return True
        except Exception as e:
            print(f"\n✗ Error al guardar JSON: {str(e)}")
            return False

    def load_from_json(self, filename: str = 'watches_data.json'):
        """Carga los datos desde un archivo JSON"""
        try:
            with open(filename, 'r', encoding='utf-8') as f:
                self.watches = json.load(f)
            print(f"✓ Datos cargados desde {filename}")
            return True
        except Exception as e:
            print(f"✗ Error al cargar JSON: {str(e)}")
            return False


def main():
    import os

    # Eliminar JSON anterior si existe
    if os.path.exists('watches_data.json'):
        os.remove('watches_data.json')
        print("✓ Archivo JSON anterior eliminado\n")

    scraper = AmazonWatchesScraper()

    # Scraping de relojes
    scraper.scrape_watches(max_pages=5)

    # Guardar en JSON
    scraper.save_to_json('watches_data.json')


if __name__ == "__main__":
    main()
