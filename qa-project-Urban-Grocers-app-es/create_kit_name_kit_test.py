import sender_stand_request
import data



def get_kit_body(name):
    cuerpo_actual = data.kit_body.copy()
    cuerpo_actual["name"] = name
    return cuerpo_actual


#  Código 201
def positive_assert(name):
    auth_token = sender_stand_request.get_new_user_token()
    kit_body = get_kit_body(name)

    respuesta = sender_stand_request.post_new_client_kit(kit_body, auth_token)

    assert respuesta.status_code == 201
    assert respuesta.json()["name"] == name


# negativos (Código 400)
def negative_assert_code_400(name):
    auth_token = sender_stand_request.get_new_user_token()
    kit_body = get_kit_body(name)

    respuesta = sender_stand_request.post_new_client_kit(kit_body, auth_token)

    assert respuesta.status_code == 400



#  Lista de comprobación de pruebas


# 1. El número permitido de caracter de solo 1
def test_create_kit_1_letter_in_name_get_success_response():
    positive_assert("a")

# 2. El número permitido de caracteres de 511 caracteres
def test_create_kit_511_letter_in_name_get_success_response():
    nombre_511 = "AbcdabcdabcdabcdabcdabcdabcdabcdabcdabcdabcdabcdabcdabcdabcdabcdabcdabcdabcdabcdabcdabcdabcdabcdabcdabcdabcdabcdabcdabcdabcdabcdabcdabcdabcdabcdabcdabcdabcdabcdabcdabcdabcdabcdabcdabcdabcdabcdabcdabcdabcdabcdabcdabcdabcdabcdabcdabcdabcdabcdabcdabcdabcdabcdAbcdabcdabcdabcdabcdabcdabcdabcdabcdabcdabcdabcdabcdabcdabcdabcdabcdabcdabcdabcdabcdabcdabcdabcdabcdabcdabcdabcdabcdabcdabcdabcdabcdabcdabcdabcdabcdabcdabcdabcdabcdabcdabcdabcdabcdabcdabcdabcdabcdabcdabcdabcdabcdabcdabcdabcdabcdabcdabcdabcdabcdabcdabcdabC"
    positive_assert(nombre_511)

# 3. El número de caracteres es menor que la cantidad permitida de 0
def test_create_kit_empty_name_get_error_response():
    negative_assert_code_400("")

# 4. El número de caracteres es mayor que la cantidad permitida de 512 caracteres
def test_create_kit_512_letter_in_name_get_error_response():
    nombre_512 = "AbcdabcdabcdabcdabcdabcdabcdabcdabcdabcdabcdabcdabcdabcdabcdabcdabcdabcdabcdabcdabcdabcdabcdabcdabcdabcdabcdabcdabcdabcdabcdabcdabcdabcdabcdabcdabcdabcdabcdabcdabcdabcdabcdabcdabcdabcdabcdabcdabcdabcdabcdabcdabcdabcdabcdabcdabcdabcdabcdabcdabcdabcdabcdabcdAbcdabcdabcdabcdabcdabcdabcdabcdabcdabcdabcdabcdabcdabcdabcdabcdabcdabcdabcdabcdabcdabcdabcdabcdabcdabcdabcdabcdabcdabcdabcdabcdabcdabcdabcdabcdabcdabcdabcdabcdabcdabcdabcdabcdabcdabcdabcdabcdabcdabcdabcdabcdabcdabcdabcdabcdabcdabcdabcdabcdabcdabcdabcdabcD"
    negative_assert_code_400(nombre_512)

# 5. Permite caracteres especiales
def test_create_kit_special_characters_in_name_get_success_response():
    positive_assert("\"№%@\",")

# 6. Permite espacios
def test_create_kit_spaces_in_name_get_success_response():
    positive_assert(" A Aaa ")

# 7. Permite números
def test_create_kit_numbers_in_name_get_success_response():
    positive_assert("123")

# 8. El parámetro no se pasa en la solicitud
def test_create_kit_no_name_parameter_get_error_response():
    auth_token = sender_stand_request.get_new_user_token()
    kit_body = data.kit_body.copy()
    kit_body.pop("name")
    respuesta = sender_stand_request.post_new_client_kit(kit_body, auth_token)
    assert respuesta.status_code == 400

# 9. Se ha pasado un tipo de parámetro diferente
def test_create_kit_int_type_name_parameter_get_error_response():
    auth_token = sender_stand_request.get_new_user_token()
    cuerpo_numero = {"name": 123}
    respuesta = sender_stand_request.post_new_client_kit(cuerpo_numero, auth_token)
    assert respuesta.status_code == 400




