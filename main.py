from fastapi import Depends, FastAPI, Query
import requests

from auth.dependencies import get_current_user, require_admin
from auth.models import TokenData
from auth.router import router as auth_router

app = FastAPI()
app.include_router(auth_router)


@app.get('/api/hello')
def hello_world():
    '''

    Endpoint Hello World

    '''
    return {'Hello': 'World'}


@app.get('/api/restaurantes/')
def get_restaurantes(
    restaurante: str = Query(None),
    current_user: TokenData = Depends(get_current_user),
):
    '''

    Endpoint Restaurantes e Cardapios (requer autenticação)

    '''
    url = 'https://guilhermeonrails.github.io/api-restaurantes/restaurantes.json'

    response = requests.get(url)

    if response.status_code == 200:
        dados_json = response.json()
        if restaurante is None:
            return {'Dados': dados_json}

        dados_restaurante = []

        for item in dados_json:
            if item['Company'] == restaurante:
                dados_restaurante.append({
                    "item": item['Item'],
                    "price": item['price'],
                    "description": item['description']
                })

        return {'Restaurante': restaurante, 'Cardapio': dados_restaurante}
    else:
        return {'Erro': f'{response.status_code} - {response.text}'}


@app.delete('/api/restaurantes/')
def delete_restaurante(
    restaurante: str = Query(...),
    current_user: TokenData = Depends(require_admin),
):
    '''

    Endpoint para deletar restaurante (requer role admin)

    '''
    return {
        'mensagem': f'Restaurante {restaurante} removido com sucesso',
        'usuario': current_user.username,
    }
