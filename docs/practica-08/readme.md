# Desarrollo de una API REST con Flask

**Repositorio:** Automatizacion-de-redes  
**Fecha:** 2 de diciembre de 2026

## 1. Objetivo de la API

Desarrollar una API REST con Python y Flask que permita consultar, registrar, actualizar y eliminar dispositivos de red mediante solicitudes HTTP. La información se almacena en el archivo `dispositivos.json`, de manera que los cambios puedan conservarse al detener y volver a iniciar la aplicación.

## 2. Tecnologías utilizadas

| Tecnología | Uso |
|---|---|
| Python 3.13.15 | Lenguaje de programación de la aplicación. |
| Flask 3.1.3 | Desarrollo de la API y definición de las rutas. |
| JSON | Almacenamiento e intercambio de información. |
| HTTP | Comunicación entre el cliente y la API. |
| Visual Studio Code | Desarrollo y organización del proyecto. |
| PowerShell | Ejecución de comandos y solicitudes HTTP. |
| unittest | Ejecución de pruebas unitarias. |
| Git y GitHub | Control de versiones y actualización del repositorio. |

## 3. Estructura de archivos

Se conservaron los archivos de las prácticas anteriores y se incorporó la carpeta `api` dentro de `src`. A continuación se muestran los archivos relacionados con esta práctica:

```text
Automatizacion-de-redes/
├── data/
│   └── dispositivos.json
├── docs/
│   └── practica-08/
│       ├── README.md
│       └── evidencias/
├── src/
│   ├── api/
│   │   └── app.py
│   └── gestion_datos.py
├── tests/
│   └── test_gestion_datos.py
└── requirements.txt
```

- `app.py`: contiene la aplicación Flask, las funciones de lectura y escritura y los endpoints CRUD.
- `gestion_datos.py`: conserva las funciones de gestión y validación de las prácticas anteriores.
- `dispositivos.json`: almacena los registros de los dispositivos de red.
- `test_gestion_datos.py`: contiene las pruebas unitarias existentes.
- `requirements.txt`: registra las dependencias del proyecto.

## 4. Instalación de dependencias

Desde la raíz del repositorio, utilizando el entorno virtual existente `.venv`, se instalan las dependencias con el siguiente comando:

```powershell
.\.venv\Scripts\python.exe -m pip install -r requirements.txt
```

Durante la preparación del proyecto se instaló Flask y se actualizó el archivo de dependencias. Para comprobar su instalación se utiliza:

```powershell
.\.venv\Scripts\python.exe -c "import flask; print('Flask instalado correctamente')"
```

## 5. Ejecución de Flask

Desde la raíz del repositorio, ejecutar:

```powershell
.\.venv\Scripts\python.exe src/api/app.py
```

El servidor se ejecuta localmente en `http://127.0.0.1:5000/`. Al ingresar a esta dirección desde el navegador, se obtiene una respuesta JSON que confirma el funcionamiento de la API.

Para detener el servidor se utiliza `Ctrl + C`. Las pruebas HTTP se realizan desde otra terminal de PowerShell, manteniendo el servidor en ejecución.

## 6. Descripción de los endpoints

| Método HTTP | Endpoint | Descripción | Código esperado |
|---|---|---|---|
| GET | `/` | Comprueba el funcionamiento de la API. | 200 |
| GET | `/api/dispositivos` | Consulta todos los dispositivos. | 200 |
| GET | `/api/dispositivos/<int:id>` | Consulta un dispositivo por ID. | 200, 404 |
| POST | `/api/dispositivos` | Registra un dispositivo. | 201, 400 |
| PUT | `/api/dispositivos/<int:id>` | Actualiza los datos de un dispositivo existente. | 200, 400, 404 |
| DELETE | `/api/dispositivos/<int:id>` | Elimina un dispositivo por ID. | 200, 404 |

El identificador de la ruta debe sustituirse por el ID real del dispositivo. Las rutas pueden compartir la misma dirección cuando utilizan métodos HTTP diferentes.

## 7. Operaciones CRUD

- **Create (POST):** recibe un objeto JSON, verifica los campos obligatorios, genera un identificador y guarda el nuevo registro.
- **Read (GET):** permite consultar la lista completa de dispositivos o recuperar un registro mediante su identificador.
- **Update (PUT):** busca un dispositivo por ID y modifica su nombre, tipo, dirección IP y estado sin cambiar su identificador.
- **Delete (DELETE):** elimina el dispositivo que coincide con el ID solicitado y guarda los cambios en el archivo JSON.

Las funciones `cargar_dispositivos()` y `guardar_dispositivos()` permiten leer y escribir los registros. En POST y PUT se comprueba que los datos recibidos sean un objeto JSON y que los campos `nombre`, `tipo`, `ip` y `estado` estén presentes y sean cadenas de texto no vacías.

## 8. Ejemplos de solicitudes y respuestas

Los siguientes ejemplos corresponden a las operaciones realizadas durante la práctica. Las solicitudes que modifican información son ejemplos de prueba y no necesitan repetirse si ya se realizaron.

### GET: consultar dispositivos

```powershell
Invoke-WebRequest -Uri "http://127.0.0.1:5000/api/dispositivos" -Method GET -UseBasicParsing
```

La API devuelve una lista JSON con los dispositivos registrados. Para consultar un solo dispositivo se agrega su ID a la dirección. Por ejemplo, `GET /api/dispositivos/1` devuelve el router R1 con código 200.

### POST: registrar un dispositivo

```powershell
$datos = @{
    nombre = "Router-R3"
    tipo = "Router"
    ip = "192.168.1.5"
    estado = "Activo"
} | ConvertTo-Json

Invoke-WebRequest -Uri "http://127.0.0.1:5000/api/dispositivos" -Method POST -ContentType "application/json" -Body $datos -UseBasicParsing
```

Respuesta obtenida (201 Created):

```json
{
    "dispositivo": {
        "estado": "Activo",
        "id": 6,
        "ip": "192.168.1.5",
        "nombre": "Router-R3",
        "tipo": "Router"
    },
    "mensaje": "Dispositivo registrado correctamente"
}
```

### PUT: actualizar un dispositivo

```powershell
$datos = @{
    nombre = "Router-R3"
    tipo = "Router"
    ip = "192.168.1.5"
    estado = "Inactivo"
} | ConvertTo-Json

Invoke-WebRequest -Uri "http://127.0.0.1:5000/api/dispositivos/6" -Method PUT -ContentType "application/json" -Body $datos -UseBasicParsing
```

Respuesta obtenida (200 OK):

```json
{
    "dispositivo": {
        "estado": "Inactivo",
        "id": 6,
        "ip": "192.168.1.5",
        "nombre": "Router-R3",
        "tipo": "Router"
    },
    "mensaje": "Dispositivo actualizado correctamente"
}
```

### DELETE: eliminar un dispositivo

```powershell
Invoke-WebRequest -Uri "http://127.0.0.1:5000/api/dispositivos/6" -Method DELETE -UseBasicParsing
```

Respuesta obtenida (200 OK):

```json
{
    "mensaje": "Dispositivo eliminado correctamente"
}
```

### Respuestas de error

Al consultar, actualizar con datos válidos o eliminar un identificador inexistente, la API está diseñada para devolver el código 404:

```json
{
    "error": "Dispositivo no encontrado"
}
```

Al enviar una solicitud PUT con información incompleta, se espera el código 400. Por ejemplo:

```json
{
    "error": "Falta el campo obligatorio: tipo"
}
```

Durante las pruebas se observaron ambos mensajes de error. Las capturas de PowerShell correspondientes muestran los mensajes, aunque no presentan explícitamente el código HTTP numérico.

## 9. Evidencias de ejecución

### Preparación del entorno

Comprobación de Flask y las dependencias en requirements.txt.

![Comprobación de Flask y las dependencias en requirements.txt.](evidencias/02-dependencias.webp)

### Primera API y manejo de JSON

Verificación de Flask e inicio del servidor local.

![Verificación de Flask e inicio del servidor local.](evidencias/04-inicio-flask.png)

Respuesta JSON de la ruta principal.

![Respuesta JSON de la ruta principal.](evidencias/05-respuesta-inicial.webp)

Comprobación de las funciones de lectura y escritura.

![Comprobación de las funciones de lectura y escritura.](evidencias/07-prueba-json.png)

### A y B. READ: consulta de dispositivos

Consulta de los cinco dispositivos originales.

![Consulta de los cinco dispositivos originales.](evidencias/08-get-lista.webp)

Consulta del dispositivo R1 mediante su ID.

![Consulta del dispositivo R1 mediante su ID.](evidencias/09-get-id.webp)

Respuesta al consultar un ID inexistente.

![Respuesta al consultar un ID inexistente.](evidencias/10-get-inexistente.webp)

### C. CREATE: registro de un dispositivo

Registro de Router-R3 con ID 6 y respuesta HTTP 201.

![Registro de Router-R3 con ID 6 y respuesta HTTP 201.](evidencias/11-post.webp)

### D. UPDATE: actualización de un dispositivo

Actualización del estado de Router-R3 con ID 6 y respuesta HTTP 200.

![Actualización del estado de Router-R3 con ID 6 y respuesta HTTP 200.](evidencias/13-put.webp)

Consulta de Router-R3 con estado Inactivo.

![Consulta de Router-R3 con estado Inactivo.](evidencias/14-get-actualizado.webp)

Rechazo de una actualización con un ID inexistente.

![Rechazo de una actualización con un ID inexistente.](evidencias/15-put-inexistente.webp)

Rechazo de una solicitud con campos obligatorios faltantes.

![Rechazo de una solicitud con campos obligatorios faltantes.](evidencias/16-put-incompleto.webp)

### E. DELETE: eliminación de un dispositivo

Eliminación de Router-R3 y respuesta HTTP 200.

![Eliminación de Router-R3 y respuesta HTTP 200.](evidencias/17-delete.webp)

Consulta de los dispositivos restantes después de la eliminación.

![Consulta de los dispositivos restantes después de la eliminación.](evidencias/18-lista-eliminado.webp)

Rechazo al eliminar un identificador inexistente.

![Rechazo al eliminar un identificador inexistente.](evidencias/19-delete-inexistente.webp)

Comprobación de que el archivo JSON conserva los cinco registros originales.

![Comprobación de que el archivo JSON conserva los cinco registros originales.](evidencias/20-json-eliminado.webp)

### F. Integración de endpoints

Comprobación de las seis rutas de la API mediante el comando de Flask.

![Comprobación de las seis rutas de la API mediante el comando de Flask.](evidencias/21-rutas.png)

### Ejecución y persistencia de la información

Se registró nuevamente Router-R3 para comprobar la conservación de los datos.

Comprobación del dispositivo guardado en el archivo JSON.

![Comprobación del dispositivo guardado en el archivo JSON.](evidencias/23-json-persistencia.webp)

Reinicio del servidor Flask.

![Reinicio del servidor Flask.](evidencias/24-reinicio.png)

**Comprobación pendiente de documentar:** consultar nuevamente `http://127.0.0.1:5000/api/dispositivos/6` después del reinicio y agregar la captura de la respuesta de la API.

### Pruebas unitarias

Ejecución exitosa de las ocho pruebas unitarias.

![Ejecución exitosa de las ocho pruebas unitarias.](evidencias/26-pruebas.png)

Se ejecutó el comando ` .\.venv\Scripts\python.exe -m unittest discover -s tests -v ` y se obtuvo el resultado `OK`: ocho pruebas exitosas, sin fallos, en 0.027 segundos. Se comprobaron las funciones de lectura, búsqueda y validación desarrolladas en la práctica anterior.

## 10. Conclusiones del equipo

Durante esta práctica aprendimos a utilizar Flask para administrar los dispositivos de red mediante una API REST. Las funciones que desarrollamos anteriormente nos sirvieron como base para trabajar con los registros del archivo JSON. Al realizar las solicitudes GET, POST, PUT y DELETE, pudimos distinguir cómo se consulta, registra, modifica y elimina la información. También comprobamos que la elección correcta del identificador es importante para evitar modificar un dispositivo diferente al solicitado. Las ocho pruebas unitarias se ejecutaron sin errores, lo que nos permitió verificar que las funciones de las prácticas anteriores continuaban funcionando.
