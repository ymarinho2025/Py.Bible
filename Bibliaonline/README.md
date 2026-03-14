A bibliaonline.py importa o BeautifulSoup do bs4

- usa a variavel soup para separar determinado texto do HTML:
soup = BeautifulSoup(response.text, "html.parser")

- acha o texto no <span> que possui class="t"
texto = soup.find("span", class_="t")

- printa o nome do verso
print(f"{book.capitalize()} {chapter}:{verse}")

- printa o texto em formato de texto
print(texto.text.strip())