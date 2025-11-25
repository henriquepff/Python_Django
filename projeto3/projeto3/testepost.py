import requests

url = 'http://localhost:8000/api/autores/' # URL do endpoint de autores
token = 'bb55a74474ed1b1b45f618f0c702f764052f87ee' # Token de autenticação

data = { # Dados do novo autor
    'nome': 'Clarice Lispector'
}

headers = { # Cabeçalhos da requisição
    'Authorization': f'Token {token}',
    'Content-Type': 'application/json'
}

response = requests.post(url, json=data, headers=headers) # Envia o POST

if response.status_code == 201: # Verifica o resultado
    print('Autor criado com sucesso:', response.json())
else:
    print('Erro ao criar autor:', response.status_code, response.text)
