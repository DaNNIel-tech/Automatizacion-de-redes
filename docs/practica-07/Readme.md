
# Práctica 07. Organización de datos y API REST

## 1. Objetivo

Organizar la información de los dispositivos de red mediante
formatos estructurados, desarrollar funciones en Python para
su lectura, consulta y validación, comprobar su funcionamiento
mediante pruebas unitarias y diseñar los endpoints de una API REST.

## 2. Descripción de los datos utilizados

Se utilizó la topología 3 desarrollada en GNS3, conformada
por un router Cisco IOSv, dos switches Ethernet y dos
computadoras VPCS.

| ID | Nombre | Tipo | Dirección IP | Estado | Función |
|---|---|---|---|---|---|
| 1 | R1 | Router | 192.168.20.1 / 192.168.30.1 | Activo | Enrutamiento |
| 2 | Switch1 | Switch | No aplica | Activo | Conmutación |
| 3 | Switch2 | Switch | No aplica | Activo | Conmutación |
| 4 | PC1 | VPCS | 192.168.20.2 | Activo | Equipo terminal |
| 5 | PC2 | VPCS | 192.168.30.2 | Activo | Equipo terminal |

El router R1 cuenta con dos interfaces que permiten la
comunicación entre las redes 192.168.20.0/24 y 192.168.30.0/24.

Los switches Ethernet básicos no cuentan con una dirección
IP de administración.

### Evidencias

![Repositorio](evidencias/01-repositorio.png)

![Topología](evidencias/02-topologia.png)

![Router R1](evidencias/03-informacion-router.png)

![PC1](evidencias/04-informacion-PC1.png)

![PC2](evidencias/05-informacion-PC2.png)

### Organización de datos

La información de los cinco dispositivos se almacenó
en el archivo data/dispositivos.json mediante un arreglo
de objetos con identificadores únicos.

![Archivo JSON](evidencias/08-archivo-json.png)

![Validación JSON](evidencias/09-validacion-json.png)

## 3. Formatos de datos

JSON permite organizar información mediante objetos,
arreglos y pares de clave y valor.

YAML utiliza la indentación para organizar los datos,
facilitando su lectura y edición.

XML representa información mediante etiquetas de
apertura y cierre.

| Característica | JSON | YAML | XML |
|---|---|---|---|
| Estructura | Objetos y arreglos | Indentación | Etiquetas |
| Legibilidad | Alta | Muy alta | Moderada |
| Extensión | .json | .yaml | .xml |
| Uso | API | Configuración | Intercambio de datos |
| Cantidad de texto | Reducida | Reducida | Mayor |

Se seleccionó JSON como formato principal del proyecto
debido a su compatibilidad con Python y facilidad para
intercambiar información mediante una API REST.

### Evidencias

![Formato JSON](evidencias/16-formato-json.png)

![Formato YAML](evidencias/17-formato-yaml.png)

![Formato XML](evidencias/18-formato-xml.png)

## 4. Funciones desarrolladas

Las funciones se encuentran en el archivo
src/gestion_datos.py.

| Función | Datos de entrada | Proceso | Resultado |
|---|---|---|---|
| cargar_dispositivos | Ruta del JSON | Lee el archivo | Lista de dispositivos |
| buscar_dispositivo | Lista e ID | Busca una coincidencia | Dispositivo o None |
| validar_dispositivo | Diccionario | Valida campos obligatorios | True o False |

La función de validación comprueba que los campos nombre,
tipo, ip y estado existan, sean cadenas de texto y no
estén vacíos.

### Evidencias

![Funciones Python](evidencias/10-gestion-datos.png)

![Consulta de dispositivos](evidencias/11-consulta-dispositivos.png)

## 5. Pruebas unitarias

Se utilizó el módulo unittest de Python para comprobar
el funcionamiento independiente de las funciones.

Las pruebas se encuentran en el archivo
tests/test_gestion_datos.py.

| No. | Prueba | Resultado esperado |
|---|---|---|
| 1 | Buscar dispositivo existente | Encontrar R1 |
| 2 | Buscar dispositivo inexistente | None |
| 3 | Validar dispositivo correcto | True |
| 4 | Validar dispositivo incompleto | False |
| 5 | Cargar archivo JSON | Recuperar los datos |
| 6 | Validar nombre vacío | False |
| 7 | Validar IP vacía | False |
| 8 | Validar tipo incorrecto | False |

Se utilizaron archivos temporales para comprobar la
lectura de JSON sin modificar los datos originales.

### Evidencias

![Pruebas unitarias](evidencias/12-pruebas-unitarias.png)

![Pruebas adicionales](evidencias/14-pruebas-adicionales.png)

## 6. Comandos utilizados

Validación del archivo JSON:

    python -m json.tool data/dispositivos.json

Comprobación de las funciones:

    python src/prueba_gestion.py

Ejecución de las pruebas unitarias:

    python -m unittest discover -s tests -v

## 7. Resultados obtenidos

En la primera ejecución se realizaron cinco pruebas
unitarias. Posteriormente, se incorporaron tres pruebas
adicionales, alcanzando un total de ocho.

Resultado esperado de la ejecución final:

    Ran 8 tests
    OK

Las pruebas permiten comprobar la lectura, búsqueda y
validación de información en los casos evaluados.

### Evidencias

![Ejecución inicial](evidencias/13-ejecucion-pruebas.png)

![Resultados finales](evidencias/15-resultados-ocho-pruebas.png)

## 8. Fundamentos de API REST

### API

Interfaz que permite la comunicación y el intercambio
de información entre aplicaciones.

### Función de una API

Permite acceder a los datos y operaciones de un sistema
sin necesidad de conocer su funcionamiento interno.

### REST

Representational State Transfer. Es un estilo de arquitectura
de software basado en recursos y en la comunicación entre
clientes y servidores.

### Recurso

Elemento de información que puede ser administrado mediante
una API, como los dispositivos de red del proyecto.

### Endpoint

Dirección mediante la cual se accede a un recurso de la API.

### HTTP

Protocolo que permite intercambiar información entre
clientes y servidores mediante solicitudes y respuestas.

### Solicitud y respuesta HTTP

La solicitud es el mensaje enviado por el cliente para
realizar una operación. La respuesta es el mensaje que
devuelve el servidor con el resultado.

### Métodos HTTP

| Método | Operación | Aplicación |
|---|---|---|
| GET | Consultar | Obtener información de dispositivos |
| POST | Crear | Registrar un dispositivo |
| PUT | Actualizar | Reemplazar información de un dispositivo |
| DELETE | Eliminar | Eliminar un dispositivo del registro |

### Códigos de estado HTTP

| Código | Significado |
|---|---|
| 200 | Operación exitosa |
| 201 | Recurso creado |
| 204 | Operación exitosa sin contenido |
| 400 | Solicitud incorrecta |
| 404 | Recurso no encontrado |
| 409 | Conflicto |
| 500 | Error interno del servidor |

## 9. Diseño de endpoints

El recurso principal de la API será:

    /api/dispositivos

| Método | Endpoint | Datos de entrada | Operación | Respuesta | Código HTTP |
|---|---|---|---|---|---|
| GET | /api/dispositivos | Ninguno | Consultar todos | Lista JSON | 200 |
| GET | /api/dispositivos/1 | ID | Consultar dispositivo | Dispositivo encontrado | 200, 404 |
| POST | /api/dispositivos | Datos JSON | Registrar | Dispositivo creado | 201, 400 |
| PUT | /api/dispositivos/1 | ID y datos completos | Actualizar | Dispositivo actualizado | 200, 400, 404 |
| DELETE | /api/dispositivos/1 | ID | Eliminar | Sin contenido | 204, 404 |

### Ejemplo de consulta

    GET /api/dispositivos/1

Respuesta esperada: 200 OK.

    {
        "id": 1,
        "nombre": "R1",
        "tipo": "Router",
        "ip": "192.168.20.1",
        "ip_secundaria": "192.168.30.1",
        "estado": "Activo",
        "funcion": "Enrutamiento entre redes"
    }

La implementación de la API mediante Flask se realizará
en las siguientes prácticas.

## 10. Conclusiones

Durante esta práctica aprendimos a organizar la información
de los dispositivos de red y representarla mediante diferentes
formatos de datos. El uso de Python nos permitió desarrollar
funciones para consultar y validar la información almacenada.

Las pruebas unitarias nos ayudaron a comprender la importancia
de comprobar el comportamiento de las funciones antes de
integrarlas en un sistema más completo. También identificamos
cómo los métodos HTTP y los endpoints permitirán administrar
los dispositivos mediante una API REST.

El trabajo realizado servirá como base para continuar con
el desarrollo del proyecto integrador.

## 11. Referencias

- Python: https://docs.python.org/3/library/json.html
- Unittest: https://docs.python.org/3/library/unittest.html
- YAML: https://yaml.org/spec/1.2/
- XML: https://www.w3.org/TR/xml/
- API REST: https://www.ibm.com/think/topics/rest-apis
- Métodos HTTP: https://developer.mozilla.org/es/docs/Web/HTTP/Reference/Methods
- Códigos HTTP: https://developer.mozilla.org/es/docs/Web/HTTP/Reference/Status
