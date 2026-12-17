# Urban Routes - Pruebas Automatizadas

## Descripción del proyecto

Este proyecto contiene pruebas automatizadas para comprobar el funcionamiento de la aplicación Urban Routes. El flujo de solicitud de un taxi se divide en 9 pruebas independientes, cada una con sus propias assertions.

## Tecnologías y técnicas utilizadas

- Python
- Selenium WebDriver
- Pytest
- Git y GitHub
- Patrón Page Object Model (POM)
- Esperas explícitas con WebDriverWait
- Recuperación automática del código de confirmación telefónica mediante `retrieve_phone_code()`

## Estructura del proyecto

| Archivo | Contenido |
|---|---|
| `helpers.py` | Función `retrieve_phone_code()` para obtener el código SMS. |
| `pages.py` | Clase `UrbanRoutesPage`: localizadores, métodos de interacción y métodos de lectura. No contiene assertions. |
| `main.py` | Clase `TestUrbanRoutes`: casos de prueba, imports de `pages.py` y `helpers.py`, y assertions. |
| `data.py` | Datos de prueba (URL, direcciones, teléfono, tarjeta, mensaje). |

## Pruebas implementadas

Cada prueba abre su propio navegador, prepara sus precondiciones y puede ejecutarse de forma independiente.

| Prueba | Qué valida |
|---|---|
| `test_1_set_initial_address` | Los campos "Desde" y "Hasta" contienen las direcciones ingresadas. |
| `test_2_select_comfort_tariff` | La tarifa Comfort queda seleccionada. |
| `test_3_register_phone_number` | El teléfono se ingresa y aparece el campo del código de confirmación. |
| `test_4_add_credit_card` | La tarjeta se agrega y el método de pago muestra "Tarjeta". |
| `test_5_confirm_security_code` | Tras confirmar el código SMS, el teléfono queda registrado en la solicitud. |
| `test_6_send_message_to_driver` | El mensaje para el conductor se escribe correctamente. |
| `test_7_order_blanket_and_tissues` | El switch de manta y pañuelos queda activado. |
| `test_8_order_two_ice_creams` | El contador de helados muestra 2. |
| `test_9_taxi_search_modal_appears` | Aparece el modal de búsqueda de taxi. |

## Cómo ejecutar las pruebas

### Requisitos previos

Tener instalado:

- Python
- Google Chrome
- Git

### Instalación de Selenium y Pytest

Desde la carpeta raíz del proyecto, ejecutar:

    pip install selenium pytest

### Ejecutar las pruebas

Desde la carpeta raíz del proyecto ejecutar:

    python -m pytest main.py -s

Resultado esperado:

    9 passed
