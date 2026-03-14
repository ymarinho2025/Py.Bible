import requests
from bs4 import BeautifulSoup
from books import books

version = input("Digite a versão da Bíblia (ex: ara, nvi, acf): ").lower().strip()
book = input("Digite o nome do livro: ").lower().strip()
chapter = input("Digite o número do capítulo: ").strip()
verse = input("Digite o número do versículo: ").strip()

if book not in books:
    print("Livro não encontrado.")
    exit()

url = f"https://www.bibliaonline.com.br/{version}/{books[book]}/{chapter}/{verse}"

response = requests.get(url)

if response.status_code != 200:
    print("Erro ao acessar o site.")
    exit()

soup = BeautifulSoup(response.text, "html.parser")

texto = soup.find("span", class_="t")

if texto:
    print(f"{book.capitalize()} {chapter}:{verse}")
    print(texto.text.strip())
else:
    print("Não foi possível localizar o versículo.")