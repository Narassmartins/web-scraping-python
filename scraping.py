import requests
from bs4 import BeautifulSoup
import csv
import time
from urllib.parse import urljoin

site = 'https://books.toscrape.com/'

def ler_pagina(url):
    resposta = requests.get(url, timeout=30)
    resposta.raise_for_status()
    time.sleep(1)
    return BeautifulSoup(resposta.content, 'html.parser')

inicio = ler_pagina(site)
categorias = inicio.select('.side_categories ul ul li a')
total = 0

with open('produtos.csv', 'w', newline='', encoding='utf-8-sig') as arquivo:
    escritor = csv.writer(arquivo, delimiter=';')
    escritor.writerow(['Produto', 'Categoria', 'Preco (GBP)'])

    for link in categorias:
        categoria = link.get_text(strip=True)
        url = urljoin(site, link['href'])

        while url:
            pagina = ler_pagina(url)
            for livro in pagina.select('article.product_pod'):
                nome = livro.select_one('h3 a')['title']
                preco = livro.select_one('.price_color').get_text(strip=True)
                escritor.writerow([nome, categoria, preco.replace('£', '')])
                total += 1

            proxima = pagina.select_one('li.next a')
            url = urljoin(url, proxima['href']) if proxima else None

print(f'{total} produtos salvos em produtos.csv')
