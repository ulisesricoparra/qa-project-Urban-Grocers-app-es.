Proyecto en Urban Grocers

Descripción
Contiene pruebas automatizadas en validar la API de Urban Grocers, específicamente en creación de kits para un usuarios. 
Las pruebas verifican los límites de longitud, caracteres permitidos, parámetros ausentes y tipos de datos incorrectos.

Fuente de Documentación Utilizada

Para conocer las especificaciones de los endpoints, códigos y estructura se utilizó la documentación API apiDoc.

Tecnologías y Técnicas Utilizadas

Python: Lenguaje de programación.
Requests: Librería de Python utilizada para enviar las peticiones HTTP y gestionar los encabezados.
Pytest: Encargado de ejecutar el testeo y generar los reportes de resultados.

- Clonar el repositorio bash
git clone <URL_DE_TU_REPOSITORIO>
cd <NOMBRE_DE_TU_CARPETA>

- Instalar las dependencias
Instala los paquetes necesarios para que el proyecto funcione: pip install pytest requests


El proyecto tiene una estructura para las pruebas de API :

`configuration.py`: Contiene las URLs base y los endpoints de la API.
`data.py`: Almacena las peticiones y datos de prueba.
`sender_stand_request.py`: Contiene las funciones que realizan las peticiones HTTP utilizando la librería `requests`.
`create_kit_test.py`: Son pruebas automatizadas con `pytest` que validan la creación de kits.
`.gitignore`: Archivo para evitar subir carpetas basura (`venv/`, `__pycache__/`, `.idea/`).

Casos de Prueba Automatizados

Caso 1 (Longitud mínima): Creación exitosa con 1 carácter. 
Caso 2 (Longitud máxima):Creación exitosa con 511 caracteres.
Caso 3 (Caracteres especiales): Uso de símbolos válidos (`"№%@,..."`).
Caso 4 (Espacios permitidos): Nombre con espacios intermedios.
Caso 5 (Números):Nombre compuesto únicamente por dígitos numéricos strings.
Caso 6 (Límite inferior inválido): Error con 0 caracteres (vacío).
Caso 7 (Límite superior inválido):Error con 512 caracteres.
Caso 8 (Campo omitido):Error cuando el parámetro `name` no se envía en el cuerpo.
Caso 9 (Tipo de dato incorrecto):Error al pasar un número entero en lugar de un texto.
