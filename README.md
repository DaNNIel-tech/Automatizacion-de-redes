## Mi estación de automatización de redes
### 1. Datos del equipo

Materia: Automatización de Infraestructura Digital I
Grupo: 3IRI2V

Integrantes:
* Carlos Daniel Guillen Rios
* Carlos Uribe Herebia
* Diego Gael Guzman Flores
* Jesús Emilio Villlarreal Aleman


### 2. Propósito de la práctica

El propósito de esta práctica fue preparar nuestra computadora para trabajar con automatización de redes.
Para esto instalamos diferentes programas que vamos a utilizar durante las siguientes prácticas, como Python, VS Code, Git, GitHub, Docker y GNS3.
También hicimos algunas pruebas para comprobar que los programas funcionaran antes de seguir con las demás prácticas.


### 3. Herramientas instaladas

Durante la práctica instalamos:

* Python
* Visual Studio Code
* Git
* GitHub
* Postman
* OpenConnect
* Docker
* GNS3
* GNS3 VM
* VMware Workstation

También instalamos la extensión de Python en VS Code y creamos un entorno virtual.


### 4. Configuración realizada

Primero instalamos Python y comprobamos desde la terminal que funcionara.
Después instalamos VS Code y la extensión de Python. Creamos la carpeta "automatizacion-redes" y seleccionamos el intérprete de Python.
También creamos un entorno virtual para el proyecto.

Para comprobar que Python funcionaba, hicimos un archivo llamado "hola_mundo.py" y lo ejecutamos desde VS Code. El resultado fue:
"Hola Mundo"

Después instalamos Git y configuramos nuestro nombre y correo.
Creamos el repositorio de GitHub llamado "automatizacion-redes", donde vamos a guardar los archivos y evidencias de las prácticas.

También instalamos Postman, OpenConnect y Docker.

Por último instalamos GNS3, descargamos la GNS3 VM, instalamos VMware Workstation e importamos la máquina virtual. Después conectamos la GNS3 VM con GNS3.


### 5. Verificación del entorno

Al terminar revisamos que las herramientas funcionaran correctamente.

| Herramienta        | Resultado             |
| ------------------ | ------------------    |
| Python             | ☒ Funciona           |
| VS Code            | ☒ Funciona           |
| Python en VS Code  | ☒ Configurado        |
| Entorno virtual    | ☒ Funciona           |
| Hola Mundo         | ☒ Ejecutado          |
| Git                | ☒ Funciona           |
| Identidad de Git   | ☒ Configurada        |
| GitHub             | ☒ Repositorio creado |
| Postman            | ☒ Funciona           |
| OpenConnect        | ☒ Instalado          |
| Docker             | ☒ Funciona           |
| GNS3               | ☒ Funciona           |
| GNS3 VM            | ☒ Disponible         |
| VMware Workstation | ☒ Funciona           |
| GNS3 VM en VMware  | ☒ Importada          |
| GNS3 + GNS3 VM     | ☒ Integradas         |

También revisamos que la documentación y las evidencias estuvieran en el repositorio de GitHub.

### 6. Estructura del proyecto

El proyecto quedó organizado de esta manera:

```text

automatizacion-redes/
│
├── .vscode/
│   └── settings.json
│
├── actividad-control-versiones/
│   └── registro.txt
├── data/
│   ├── .gitkeep
│   └── dispositivos.json
│
├── docs/
│   ├── practica-01/
│   │   ├── evidencias/
│   │   ├── instalacion.md
│   │   ├── configuracion.md
│   │   └── verificacion.md
│   │
│   ├── practica-02/
│   │   ├── README.md
│   │   ├── topologia-01/
│   │   │   ├── topologia.png
│   │   │   ├── configuracion.md
│   │   │   └── evidencias/
│   │   └── topologia-02/
│   │       ├── topologia.png
│   │       ├── configuracion.md
│   │       └── evidencias/
│   │
│   ├── practica-03/
│   │   ├── README.md
│   │   └── evidencias/
│   │
│   ├── practica-04/
│   │   ├── README.md
│   │   ├── recursos-python.md
│   │   ├── recursos-redes.md
│   │   ├── comunidades-colaboracion.md
│   │   └── evidencias/
│   │
│   ├── practica-05/
│   │   ├── README.md
│   │   └── evidencias/
│   │
│   ├── practica-06/
│   │   ├── README.md
│   │   └── evidencias/
│   │       ├── topologia_1/
│   │       ├── topologia_2/
│   │       └── topologia_3/
│   │
│   ├── practica-07/
│   │   ├── README.md
│   │   ├── formatos-datos/
│   │   ├──  evidencias/
│   │   └── requirements.txt
│   │
│   ├── practica-08/
│   │   ├── README.md
│   │   └── evidencias/
│   │
│   └── practica-09/
│       ├── README.md
│       ├── requirements.txt
│       └── evidencias/
│
├── src/
│   ├── hola_mundo.py
│   ├── dispositivos.py
│   ├── automatizacion_telnet.py
│   │
│   ├── practica_06/
│   │   ├── topologia_1_routers.py
│   │   ├── topologia_2_lan.py
│   │   └── topologia_3_dos_redes.py
│   │
│   ├── gestion_datos.py
│   │
│   └── api/
│       └── app.py
│
├── tests/
│   └── test_gestion_datos.py
│
├── .gitignore
├── README.md
└── requirements.txt

```
"README.md" tiene la información de la práctica.

"src" es donde se van a guardar los programas.

"tests" será para las pruebas.

"data" será para los datos que se utilicen.

"docs" tiene la documentación y las evidencias.

El archivo "requirements.txt" por ahora está vacío porque todavía no usamos bibliotecas externas de Python.


### 7. Problemas encontrados y soluciones

Durante la práctica tuvimos algunos problemas.

Con VMware Workstation no podíamos conseguir el instalador, así que tuvimos que pedírselo al profesor y nos lo pasó en una USB.

También tuvimos problemas para descargar la GNS3 VM porque el servidor donde estaba la descarga no estaba funcionando bien. Por eso la descarga no se podía hacer correctamente.

Con Git también tuvimos un pequeño problema porque se tuvo que agregar un `PATH` para poder conectarlo y usarlo correctamente.

Otro detalle fue que tuvimos que registrarnos en algunos programas y servicios, lo cual tomó un poco de tiempo, pero después pudimos continuar.


### 8. Conclusiones

En esta práctica instalamos varios programas que vamos a necesitar para trabajar en automatización de redes.
Al principio tuvimos algunos problemas con VMware, GNS3 VM y Git, pero pudimos solucionarlos y continuar con la práctica.
También aprendimos que los programas se van a usar juntos. Por ejemplo, usamos Python y VS Code para programar, Git y GitHub para guardar el proyecto,
Docker para trabajar con contenedores y GNS3 con VMware para hacer las prácticas de redes.

### 9. Avance del proyecto integrador

## Práctica 1 

Preparación de la estación de automatización de redes.

Estado: Completada.

Durante esta práctica preparamos las herramientas necesarias para comenzar a trabajar con automatización de redes, como Python, VS Code, Git, GitHub, Docker, GNS3, GNS3 VM y VMware Workstation.

## Práctica 2

Construcción de la red simulada en GNS3.

Estado: Completada.

Durante esta práctica construimos y configuramos dos topologías de red en GNS3.

Infraestructura construida:

* Topología básica PC-Switch-PC.
* Topología con dos routers Cisco IOSv y un switch multicapa Cisco IOSvL2.
* Configuración de direccionamiento IP.
* Pruebas de conectividad mediante ping.
* Configuración de interfaces Loopback.
* Configuración del protocolo OSPF.
* Verificación de vecinos OSPF.
* Verificación de la tabla de enrutamiento.

La primera topología permitió comprobar la comunicación entre dos computadoras conectadas mediante un switch.

La segunda topología permitió trabajar con routers y un switch multicapa, configurar sus interfaces y utilizar OSPF para intercambiar información de enrutamiento.

 ## Práctica 3: Representación de dispositivos de red con Python

Estado: Completada.

En esta práctica desarrollamos nuestro primer programa en Python para representar la información de los dispositivos que configuramos anteriormente en GNS3.

Utilizamos diccionarios, listas, ciclos, condiciones y funciones para organizar y mostrar los datos de dos routers y un switch Cisco.

También realizamos pruebas modificando temporalmente la información de los dispositivos e incorporamos una función de búsqueda que permite localizar un dispositivo mediante su nombre.

**Dispositivos utilizados:**
- R1 - Router Cisco IOSv - 10.1.1.1
- R2 - Router Cisco IOSv - 10.1.1.2
- S1 - Switch Cisco IOSvL2 - 10.1.1.3

**Documentación:** [Práctica 03](docs/practica-03/README.md)

**Código fuente:** [dispositivos.py](src/dispositivos.py)

**Próximo paso:** continuar con el desarrollo de programas que permitan consultar y automatizar información de los dispositivos de red.

 ## Práctica 4: Exploración de comunidades, documentación y recursos de colaboración.

Estado: Completada.

En esta práctica investigamos recursos técnicos
relacionados con Python, GNS3 y Netmiko.

También analizamos comunidades de colaboración
como Stack Overflow, GitHub y GNS3, identificando
su utilidad para resolver problemas técnicos.

Organizamos la información en una base de
conocimiento que servirá como apoyo durante
las siguientes prácticas del proyecto integrador.

Próximo paso:
Aplicar los recursos investigados para continuar
desarrollando programas de automatización de redes.

Documentación: 

[Práctica 04](docs/practica-04/README.md)

### 10.Preguntas de análisis
1. ¿Por qué es útil representar la información de los dispositivos mediante un programa?
Porque nos permite tener organizada la información de nuestra red en un solo lugar, consultar los datos de cada dispositivo y realizar cambios sin tener que revisar todo manualmente.
2. ¿Qué ventaja ofrece utilizar un diccionario para representar un dispositivo?
Nos permite guardar diferentes datos de un mismo dispositivo, como su nombre, dirección IP y estado, utilizando claves para identificarlos fácilmente.
3. ¿Qué ventaja ofrece utilizar una lista para representar varios dispositivos?
Nos facilita agrupar varios dispositivos y trabajar con todos ellos sin necesidad de crear instrucciones diferentes para cada uno.
4. ¿Qué tarea permite realizar el ciclo for?
Permite recorrer automáticamente nuestra lista de dispositivos y mostrar la información de cada uno sin repetir el mismo código varias veces.
5. ¿Para qué se utilizó la estructura if?
La utilizamos para comprobar el estado de nuestros dispositivos e identificar si estaban activos o fuera de servicio.
6. ¿Qué ventaja tiene utilizar una función?
Nos ayuda a organizar mejor el programa y reutilizar instrucciones. En nuestra práctica creamos una función para mostrar los datos de cualquier dispositivo.
7. ¿Qué información de los dispositivos podría obtener automáticamente un programa en una etapa posterior?
Podría consultar las direcciones IP, las interfaces de red, sus estados, las configuraciones y los protocolos que utilizan los dispositivos.
8. ¿Qué diferencia existe entre representar información de un dispositivo y obtener esa información directamente desde el dispositivo?
Representar información consiste en escribir y almacenar los datos dentro del programa, mientras que obtenerlos directamente significa conectarse al dispositivo y consultar su información real.
9. ¿Cómo podría evolucionar este programa para convertirse en una herramienta de automatización de redes?
Podríamos mejorarlo para conectarse a los dispositivos, consultar sus configuraciones, detectar cambios y ejecutar tareas automáticamente sin tener que hacerlo dispositivo por dispositivo.
10. ¿Qué relación existe entre esta práctica, la Práctica 2 y las siguientes prácticas del proyecto integrador?
En la Práctica 2 construimos y configuramos nuestra red en GNS3. En esta práctica utilizamos Python para representar sus dispositivos y organizar su información. Esto nos servirá como base para desarrollar programas que permitan automatizar nuestra infraestructura en las siguientes prácticas.


## Práctica 05: Mi primer script de automatización

### Descripción

En esta práctica se desarrolló un script en Python para automatizar la configuración de un router Cisco IOSv mediante el protocolo Telnet, utilizando GNS3 y Network Automation Container (NAC).

Se realizaron configuraciones de interfaces Loopback y del protocolo OSPF en el área 0, verificando los resultados mediante comandos de Cisco IOS.

### Actividades realizadas

- Creación de la topología en GNS3.
- Configuración del NAC y conectividad de red.
- Habilitación del acceso remoto mediante Telnet.
- Desarrollo y ejecución del script Python.
- Configuración de Loopback0 y Loopback1.
- Configuración de OSPF en el área 0.
- Verificación de las configuraciones y documentación de evidencias.

### Relación con el proyecto integrador

Esta práctica contribuye al proyecto integrador al implementar la automatización de configuraciones en dispositivos de red mediante Python.

Los conocimientos adquiridos permiten establecer una base para desarrollar herramientas que faciliten la administración y configuración de infraestructura de red.

### Archivos de la práctica

- [Documentación de la Práctica 05](docs/practica-05/README.md)
- [Script de automatización Telnet](src/automatizacion_telnet.py)
- [Evidencias de la práctica](docs/practica-05/evidencias/)


## Práctica 06: Automatización de dispositivos de red mediante Python y Telnet

### Descripción

En esta práctica se desarrollaron tres topologías de red en GNS3, utilizando scripts de Python para automatizar tareas de configuración y consulta de dispositivos mediante Telnet.

### Actividades realizadas

- Construcción de una topología con dos routers.
- Implementación de una red LAN.
- Interconexión de dos segmentos de red.
- Desarrollo de un script para cada topología.
- Automatización de configuraciones y consultas.
- Verificación de los resultados obtenidos.

### Relación con el proyecto integrador

Esta práctica permitió ampliar el uso de Python para automatizar diferentes escenarios de red, reduciendo la necesidad de realizar configuraciones manuales.

### Archivos de la práctica

- [Documentación de la Práctica 06](docs/practica-06/README.md)
- [Evidencias de la práctica](docs/practica-06/evidencias/)


## Práctica 07: Organización de datos y API REST

### Descripción

En esta práctica se organizó la información de los dispositivos de red mediante formatos de datos estructurados y se desarrollaron funciones en Python para consultar y validar dicha información.

También se estudiaron los fundamentos de las API REST y se diseñaron los endpoints necesarios para administrar los dispositivos.

### Actividades realizadas

- Organización de los dispositivos en un archivo JSON.
- Comparación de los formatos JSON, YAML y XML.
- Desarrollo de funciones de lectura, búsqueda y validación.
- Desarrollo de ocho pruebas unitarias mediante unittest.
- Investigación de métodos y códigos de estado HTTP.
- Diseño de los endpoints de la API REST.

### Relación con el proyecto integrador

Esta práctica estableció las bases para administrar la información de los dispositivos de red y preparar su integración con una API REST.

### Archivos de la práctica

- [Documentación de la Práctica 07](docs/practica-07/Readme.md)
- [Gestión de datos](src/gestion_datos.py)
- [Pruebas unitarias](tests/test_gestion_datos.py)
- [Datos de los dispositivos](data/dispositivos.json)
- [Evidencias de la práctica](docs/practica-07/evidencias/)


## Práctica 08: Desarrollo de una API REST con Flask

### Descripción

En esta práctica se desarrolló una API REST utilizando Python y Flask para administrar la información de los dispositivos de red mediante operaciones CRUD y solicitudes HTTP.

Se utilizó un archivo JSON para almacenar la información y conservar los cambios realizados.

### Actividades realizadas

- Instalación y configuración de Flask.
- Desarrollo de funciones de lectura y escritura de datos.
- Implementación de los métodos GET, POST, PUT y DELETE.
- Validación de los datos recibidos.
- Manejo de errores en las solicitudes HTTP.
- Pruebas de funcionamiento mediante PowerShell.
- Ejecución de las pruebas unitarias.

### Relación con el proyecto integrador

Esta práctica permitió integrar los datos de los dispositivos con una API REST, facilitando su administración sin necesidad de modificar manualmente el archivo JSON.

### Archivos de la práctica

- [Documentación de la Práctica 08](docs/practica-08/readme.md)
- [Código fuente de la API](src/api/app.py)
- [Datos de los dispositivos](data/dispositivos.json)
- [Dependencias del proyecto](requirements.txt)
- [Evidencias de la práctica](docs/practica-08/evidencias/)


## Práctica 09: Pruebas, validación y presentación del sistema de automatización

### Descripción

En esta práctica se integraron los elementos desarrollados durante las actividades anteriores y se realizaron pruebas mediante Postman para comprobar el funcionamiento de la API REST.

Se verificaron las operaciones CRUD, el almacenamiento de la información y las respuestas de la API ante solicitudes incorrectas.

### Actividades realizadas

- Verificación de la estructura del proyecto.
- Validación del archivo JSON.
- Ejecución de la API REST con Flask.
- Creación de una colección de solicitudes en Postman.
- Pruebas funcionales de las operaciones CRUD.
- Pruebas de manejo de errores.
- Verificación de los códigos HTTP 200, 201, 400, 404 y 405.
- Integración de la infraestructura simulada, los scripts de Python, los datos y la API.
- Documentación de los resultados obtenidos.

### Relación con el proyecto integrador

Esta práctica permitió comprobar el funcionamiento de los principales componentes del sistema desarrollado durante la asignatura, desde la simulación de redes hasta la administración de dispositivos mediante una API REST.

### Archivos de la práctica

- [Documentación de la Práctica 09](docs/practica-09/README.md)
- [Código fuente de la API](src/api/app.py)
- [Datos de los dispositivos](data/dispositivos.json)
- [Evidencias de la práctica](docs/practica-09/evidencias/)

