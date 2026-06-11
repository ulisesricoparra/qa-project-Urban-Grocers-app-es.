import requests
import configuration
import data



def get_new_user_token():
    cuerpo_usuario = data.user_body.copy()
    url = configuration.URL_SERVICE + configuration.CREATE_USER_PATH

    respuesta = requests.post(url, json=cuerpo_usuario)
    return respuesta.json().get("authToken")



def post_new_client_kit(kit_body, auth_token):
    url = configuration.URL_SERVICE + configuration.KITS_PATH

    
    headers = {
        "Authorization": f"Bearer {auth_token}"
    }

    return requests.post(url, json=kit_body, headers=headers)