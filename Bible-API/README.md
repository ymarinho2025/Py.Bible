A bibliaonline.py importa o BeautifulSoup do bs4

- analiza a resposta do json e pega os dados de 'reference' e 'text' e printa eles

dados = resposta.json()

print("Referência:", dados["reference"])
print("Texto:", dados["text"])