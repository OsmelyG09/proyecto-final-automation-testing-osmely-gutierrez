import requests
from utils.logger import get_logger

logger = get_logger("TestAPI")
BASE_URL = "https://jsonplaceholder.typicode.com"

def test_get_lista_usuarios():
    """
    GET: Valida código 200 y estructura JSON de la lista de usuarios.
    """
    logger.info("Ejecutando GET /users")
    response = requests.get(f"{BASE_URL}/users", timeout=10)

    assert response.status_code == 200
    data = response.json()
    assert isinstance(data, list)
    assert len(data) > 0
    assert {"id", "name", "email"}.issubset(data[0].keys())
    logger.info(f"GET /users exitoso. Total usuarios recibidos: {len(data)}")

def test_post_crear_recurso():
    """
    POST: Crea un nuevo post y valida código 201 y datos devueltos en el JSON.
    """
    payload = {
        "title": "Automatizacion QA Final",
        "body": "Prueba de creacion de recurso con Requests",
        "userId": 1
    }
    logger.info(f"Ejecutando POST /posts con payload: {payload}")
    response = requests.post(f"{BASE_URL}/posts", json=payload, timeout=10)

    assert response.status_code == 201
    body = response.json()
    assert body["title"] == payload["title"]
    assert body["userId"] == payload["userId"]
    assert "id" in body
    logger.info(f"POST /posts exitoso. ID generado: {body['id']}")

def test_delete_eliminar_recurso():
    """
    DELETE: Elimina un recurso existente y valida código de respuesta 200.
    """
    post_id = 1
    logger.info(f"Ejecutando DELETE /posts/{post_id}")
    response = requests.delete(f"{BASE_URL}/posts/{post_id}", timeout=10)

    assert response.status_code == 200
    assert response.json() == {}
    logger.info(f"DELETE /posts/{post_id} completado correctamente")

def test_encadenamiento_post_y_get():
    """
    Opcional - Encadenamiento: Crea un recurso con POST y consulta un recurso relacionado con GET.
    """
    logger.info("Iniciando flujo encadenado POST -> GET")
    create_response = requests.post(
        f"{BASE_URL}/posts",
        json={"title": "Flujo Encadenado", "body": "Test", "userId": 1},
        timeout=10
    )
    assert create_response.status_code == 201
    user_id = create_response.json()["userId"]

    # Segunda petición dependiente del userId obtenido
    user_response = requests.get(f"{BASE_URL}/users/{user_id}", timeout=10)
    assert user_response.status_code == 200
    user_data = user_response.json()
    assert user_data["id"] == user_id
    logger.info(f"Encadenamiento validado para usuario: {user_data['name']}")