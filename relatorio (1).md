# Aplicação em Python para Web Scraping

## 1. Introdução
O objetivo desta atividade é desenvolver uma aplicação em Python para coletar nomes, categorias e preços de produtos de um site. O site escolhido foi https://books.toscrape.com/, uma loja de livros simulada para praticar web scraping.

## 2. Análise da estrutura HTML
O código utiliza os seguintes elementos da estrutura HTML do site:
- `.side_categories ul ul li a`: links das categorias.
- `article.product_pod`: informações de cada livro.
- `h3 a`: nome completo do livro, no atributo `title`.
- `.price_color`: preço do livro em libras esterlinas.
- `li.next a`: link para a próxima página.

## 3. Desenvolvimento da aplicação
Foi utilizada a biblioteca requests para acessar as páginas, BeautifulSoup para localizar os dados no HTML e csv para salvar as informações. O programa percorre as categorias e verifica se existe uma próxima página até terminar a coleta. Foi colocado um intervalo de um segundo entre as requisições para reduzir a carga no site.

## 4. Código fonte

```python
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
```

## 5. Resultados esperados
O programa gera um arquivo chamado produtos.csv com três colunas: Produto, Categoria e Preco (GBP). O catálogo é conhecido por conter 1.000 livros. A quantidade efetivamente coletada será exibida no terminal após a execução. A sintaxe do código foi verificada, mas a coleta não pôde ser realizada neste ambiente por falta de conexão com o site. É necessário executar o programa para confirmar os resultados.

## 6. Desafios
Alguns possíveis desafios são identificar os elementos corretos do HTML, percorrer as páginas de cada categoria e lidar com falhas de conexão. Também é necessário respeitar as regras de acesso do site e evitar muitas requisições em pouco tempo.

## 7. Conclusão
A aplicação demonstra como Python pode ser utilizado para automatizar a coleta de informações de produtos e organizar os dados em um arquivo CSV. O site escolhido é voltado para a prática de web scraping e não exige a coleta de informações pessoais.
