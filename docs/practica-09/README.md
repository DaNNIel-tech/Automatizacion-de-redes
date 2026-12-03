
# Práctica 09. Pruebas, validación y presentación del sistema de automatización

## Objetivo

Integrar y validar el sistema de automatización y gestión de infraestructura de red mediante pruebas funcionales y de error con Postman, verificando las operaciones CRUD de la API Flask y el almacenamiento de los dispositivos en JSON.

## Desarrollo de la práctica

## Parte 1. Recuperación e integración del proyecto

### Paso 1. Verificación de la estructura del repositorio

Se abrió el repositorio Automatizacion-de-redes en Visual Studio Code. Mediante git status y Get-ChildItem -Name se revisaron el estado de Git y las carpetas del proyecto, incluidos src, data, docs, tests y el archivo requirements.txt.

![01 Estructura del repositorio](evidencias/01%20Estructura%20del%20repositorio.png)

### Paso 2. Verificación del archivo JSON

Se utilizó el comando py -m json.tool data/dispositivos.json para comprobar la sintaxis del archivo y visualizar la información almacenada de los dispositivos de red.

![02 Validacion JSON](evidencias/02%20Validacion%20JSON.png)

### Paso 3 y 4. Ejecución y comprobación de la API Flask

Se inició src/api/app.py con el intérprete del entorno virtual. El servidor local quedó disponible en http://127.0.0.1:5000.

![03 Ejecucion Flask](evidencias/03%20Ejecucion%20Flask.png)

Se consultó el endpoint /api/dispositivos desde el navegador y se visualizó la respuesta en formato JSON.

![04 Consulta API navegador](evidencias/04%20Consulta%20API%20navegador.png)

## Parte 2. Preparación de Postman

### Paso 5. Creación de la colección de Postman

Se creó la colección Proyecto Integrador - Automatización de Redes, en la que se organizaron las cinco solicitudes correspondientes a las operaciones CRUD con la dirección base del servidor Flask.

![05 Coleccion Postman](evidencias/05%20Coleccion%20Postman.png)

### Paso 6. Configuración de las solicitudes POST y PUT

Se configuraron los cuerpos de las solicitudes POST y PUT en formato raw JSON, con los campos necesarios para registrar y actualizar dispositivos.

Configuración del cuerpo JSON de PUT.

![06-1 Cuerpo PUT](evidencias/06-1%20Cuerpo%20PUT.png)

Configuración inicial del cuerpo JSON de POST.

![06-2 Cuerpo POST](evidencias/06-2%20Cuerpo%20POST.png)

Se revisó el encabezado Content-Type: application/json durante la configuración de la solicitud POST. Las respuestas 400 de esta etapa corresponden a intentos iniciales de prueba.

![06-3 Encabezados HTTP](evidencias/06-3%20Encabezados%20HTTP.png)

## Parte 3. Pruebas funcionales de la API

### Paso 7. Consulta general de dispositivos

Se ejecutó GET /api/dispositivos desde Postman. La API devolvió la lista de dispositivos en formato JSON con el código 200 OK.

![07 Consulta general](evidencias/07%20Consulta%20general.png)

### Paso 8. Consulta individual de un dispositivo

Se consultó el dispositivo con identificador 2 mediante GET /api/dispositivos/2. La respuesta 200 OK mostró la información específica del registro.

![08 Consulta individual](evidencias/08%20Consulta%20individual.png)

### Paso 9 y 10. Registro y verificación de un dispositivo

Se realizó una solicitud POST a /api/dispositivos para registrar un nuevo dispositivo. La API respondió con el código 201 Created y los datos del registro generado.

![09 Registro de dispositivo](evidencias/09%20Registro%20de%20dispositivo.png)

Posteriormente se consultó el dispositivo con identificador 7 mediante GET. La respuesta 200 OK confirmó que el registro estaba disponible.

![10 Verificacion de registro](evidencias/10%20Verificacion%20de%20registro.png)

### Paso 11 y 12. Actualización y verificación de un dispositivo

Se enviaron datos modificados mediante PUT /api/dispositivos/2. Flask devolvió el código 200 OK y la información actualizada.

![11 Actualizacion de dispositivo](evidencias/11%20Actualizacion%20de%20dispositivo.png)

Se realizó una nueva consulta GET al mismo identificador y se comprobó que los cambios se conservaron.

![12 Verificacion de actualizacion](evidencias/12%20Verificacion%20de%20actualizacion.png)

### Paso 13 y 14. Eliminación y verificación de un dispositivo

Se ejecutó DELETE /api/dispositivos/7. La respuesta 200 OK confirmó la eliminación del registro de prueba.

![13 Eliminacion de dispositivo](evidencias/13%20Eliminacion%20de%20dispositivo.png)

La consulta posterior GET /api/dispositivos/7 devolvió 404 Not Found, confirmando que el dispositivo eliminado ya no estaba disponible.

![14 Verificacion de eliminacion](evidencias/14%20Verificacion%20de%20eliminacion.png)

## Parte 4. Manejo de errores en Flask

### Paso 15. Ajuste de las validaciones en Flask

Se revisó el código de app.py, se centralizó la validación de datos y se incorporaron respuestas JSON para los errores de recursos inexistentes y métodos HTTP no permitidos. Se conservaron las operaciones CRUD y el almacenamiento en el archivo JSON.

![15 Manejo de errores Flask](evidencias/15%20Manejo%20de%20errores%20Flask.png)

### Paso 16. Consulta de un dispositivo inexistente

Se ejecutó GET /api/dispositivos/9999. La API respondió con 404 Not Found y un mensaje en formato JSON que indicó que el dispositivo no existe.

![16 Dispositivo inexistente](evidencias/16%20Dispositivo%20inexistente.png)

### Paso 17. Registro con información incompleta

Se envió una solicitud POST sin todos los campos obligatorios. Flask detectó los datos incompletos y devolvió el código 400 Bad Request con un mensaje descriptivo.

![17 Datos incompletos](evidencias/17%20Datos%20incompletos.png)

### Paso 18. Envío de un cuerpo JSON inválido

Se realizó una solicitud POST con un cuerpo JSON incorrecto. La API controló el error de formato y respondió con 400 Bad Request.

![18 JSON invalido](evidencias/18%20JSON%20invalido.png)

### Paso 19. Actualización de un dispositivo inexistente

Se envió una solicitud PUT a /api/dispositivos/9999 con un cuerpo JSON. La respuesta 404 Not Found indicó que no se encontró el dispositivo solicitado.

![19 Actualizacion inexistente](evidencias/19%20Actualizacion%20inexistente.png)

### Paso 20. Uso de un método HTTP no permitido

Se envió una solicitud POST a /api/dispositivos/1, ruta que no admite este método. La API devolvió 405 Method Not Allowed y un mensaje JSON gracias al manejo de errores incorporado en Flask.

![20 Metodo no permitido](evidencias/20%20Metodo%20no%20permitido.png)

## Parte 5. Elaboración de pruebas y registro de resultados

### Paso 21. Registro y clasificación de las pruebas

Se compararon los códigos HTTP obtenidos en Postman con los resultados esperados. Las pruebas de error se consideraron exitosas cuando la API respondió con el código previsto. El caso 405 quedó clasificado como corregido tras incorporar su respuesta JSON.

| No. | Prueba | Resultado esperado | Resultado obtenido | Clasificación |
| --- | --- | --- | --- | --- |
| 1 | Consultar dispositivos | 200 OK | 200 OK | Exitosa |
| 2 | Consultar dispositivo existente | 200 OK | 200 OK | Exitosa |
| 3 | Registrar dispositivo | 201 Created | 201 Created | Exitosa |
| 4 | Actualizar dispositivo | 200 OK | 200 OK | Exitosa |
| 5 | Eliminar dispositivo | 200 OK | 200 OK | Exitosa |
| 6 | Consultar dispositivo inexistente | 404 Not Found | 404 Not Found | Exitosa |
| 7 | Registrar información incompleta | 400 Bad Request | 400 Bad Request | Exitosa |
| 8 | Enviar JSON inválido | 400 Bad Request | 400 Bad Request | Exitosa |
| 9 | Actualizar dispositivo inexistente | 404 Not Found | 404 Not Found | Exitosa |
| 10 | Utilizar método no permitido | 405 Method Not Allowed | 405 Method Not Allowed | Corregida |

## Parte 6. Integración y demostración del proyecto final

### Paso 22. Infraestructura simulada en GNS3

Se recuperó la topología de red desarrollada durante las prácticas anteriores. La evidencia muestra un router conectado a dos switches y dos equipos finales VPCS, con los enlaces activos.

![22 Topologia GNS3](evidencias/22%20Topologia%20GNS3.png)

### Paso 23. Scripts de Python

Se identificaron los scripts disponibles en la carpeta src mediante PowerShell y se comprobó el funcionamiento del intérprete de Python ejecutando hola_mundo.py. Esta ejecución confirma el entorno de trabajo; la demostración funcional de un script de automatización de red queda por presentar.

![23-1 Listado de scripts](evidencias/23-1%20Listado%20de%20scripts.png)

Salida obtenida al ejecutar el script de prueba.

![23-2 Ejecucion Python](evidencias/23-2%20Ejecucion%20Python.png)

### Paso 24 y 25. Integración de los datos, la API y Postman

Se volvió a consultar dispositivos.json después de las operaciones realizadas. La información almacenada se relaciona con las solicitudes HTTP que procesa Flask y las respuestas que muestra Postman. Para demostrar la API y las pruebas se reutilizan las evidencias de las partes 1, 3 y 4, sin repetir capturas.

![24 Datos finales JSON](evidencias/24%20Datos%20finales%20JSON.png)

## Parte 7. Documentación final y entrega del proyecto

Se integraron las evidencias y la documentación de la práctica en `docs/practica-09/`. Para concluir la entrega del proyecto se debe exportar la colección de Postman, actualizar el README general, revisar que no existan credenciales ni información sensible y publicar los cambios en GitHub.

## Conclusión conjunta

Durante el desarrollo del proyecto aprendimos a relacionar los conocimientos adquiridos en la asignatura de Automatización de Infraestructura Digital I. Comenzamos con la simulación de redes en GNS3 y el uso de Python para trabajar con los dispositivos y sus datos. Después integramos una API REST con Flask que nos permitió consultar, registrar, modificar y eliminar información sin editar manualmente el archivo JSON. Al realizar las pruebas con Postman comprendimos mejor cómo se comunican el cliente y el servidor, la importancia de enviar los datos con el formato adecuado y cómo interpretar los códigos de estado HTTP.

Una de las dificultades que encontramos fue el manejo de solicitudes con datos incorrectos o identificadores que no existían. Al revisar el código y las respuestas de la API pudimos identificar la causa de estos problemas y mejorar las validaciones, incluyendo el control de los métodos HTTP no permitidos. También aprendimos a organizar el trabajo en un repositorio compartido y a documentar las pruebas para facilitar su revisión. Este sistema sirve como base para gestionar la información de una infraestructura de red de manera más organizada. Como mejoras futuras, consideramos incorporar una base de datos, autenticación de usuarios y pruebas automatizadas que faciliten el mantenimiento del proyecto.

## Bibliografía

GitHub. (s. f.). Creación de un repositorio para el proyecto en GitHub. Recuperado el 2 de diciembre de 2026, de https://docs.github.com/es/get-started/start-your-journey/creating-a-repository-for-your-project-on-github

GNS3. (s. f.). Getting started with GNS3. Recuperado el 2 de diciembre de 2026, de https://docs.gns3.com/docs

MDN Web Docs. (s. f.). Códigos de estado de respuesta HTTP. Recuperado el 2 de diciembre de 2026, de https://developer.mozilla.org/es/docs/Web/HTTP/Reference/Status

Pallets Projects. (s. f.). Handling application errors. Recuperado el 2 de diciembre de 2026, de https://flask.palletsprojects.com/en/stable/errorhandling/

Postman. (s. f.). Send API requests and get response data in Postman. Recuperado el 2 de diciembre de 2026, de https://learning.postman.com/docs/sending-requests/requests/

Python Software Foundation. (s. f.). json — JSON encoder and decoder. Recuperado el 2 de diciembre de 2026, de https://docs.python.org/3/library/json.html

