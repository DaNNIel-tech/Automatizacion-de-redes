# Práctica No. 6. Automatización de dispositivos de red mediante Python y Telnet

## Objetivo

Desarrollar tres topologías diferentes en GNS3 y utilizar scripts de Python para automatizar tareas de configuración y consulta en dispositivos de red mediante conexiones Telnet, comprobando que las instrucciones se ejecuten correctamente y que las respuestas puedan visualizarse desde la terminal.

## Descripción de las topologías

### Topología 1. Comunicación entre dos routers

Esta topología representa la conexión entre dos routers, permitiendo trabajar con la configuración de sus nombres e interfaces, así como consultar el estado de las interfaces para comprobar su funcionamiento.

**Script:** `topologia_1_routers.py`

### Topología 2. Red LAN

Esta topología está formada por un router, un switch y al menos una PC. Su propósito es configurar la interfaz LAN del router y consultar la configuración de red para verificar los parámetros establecidos.

**Script:** `topologia_2_lan.py`

### Topología 3. Interconexión de dos redes

Esta topología permite representar la comunicación entre dos segmentos LAN mediante un router. Se trabaja con la configuración y verificación de las interfaces correspondientes, además de consultar la tabla de rutas.

**Script:** `topologia_3_dos_redes.py`

## Función de los scripts

Cada script fue desarrollado de manera independiente para trabajar con su respectiva topología. Su funcionamiento consiste en:

1. Identificar la dirección IP del dispositivo de red.
2. Establecer una conexión mediante Telnet.
3. Acceder al dispositivo utilizando las credenciales correspondientes.
4. Enviar los comandos necesarios para realizar la configuración o consulta.
5. Recibir y mostrar las respuestas del dispositivo.
6. Cerrar correctamente la conexión.

De esta manera, los scripts permiten realizar diferentes operaciones de configuración y consulta sin tener que introducir manualmente todos los comandos desde la consola del dispositivo.

## Estructura del proyecto

```text
automatizacion-redes/
│
├── src/
│   └── practica_06/
│       ├── topologia_1_routers.py
│       ├── topologia_2_lan.py
│       └── topologia_3_dos_redes.py
│
├── docs/
│   └── practica-06/
│       ├── README.md
│       └── evidencias/
│           ├── topologia_1/
│           ├── topologia_2/
│           └── topologia_3/
│
└── README.md
```

## Procedimiento de ejecución

Para ejecutar los scripts es necesario tener disponible GNS3, Python y el repositorio del proyecto.

1. Abrir GNS3 e iniciar la topología que se desea utilizar.
2. Verificar que los dispositivos se encuentren activos y que exista conectividad con la dirección IP configurada.
3. Abrir el repositorio `automatizacion-redes` desde Visual Studio Code.
4. Abrir una terminal y ejecutar el script correspondiente.

**Topología 1:**

```bash
python src/practica_06/topologia_1_routers.py
```

**Topología 2:**

```bash
python src/practica_06/topologia_2_lan.py
```

**Topología 3:**

```bash
python src/practica_06/topologia_3_dos_redes.py
```

5. Revisar las respuestas que aparecen en la terminal.
6. Comprobar desde la consola de GNS3 que los comandos se hayan ejecutado correctamente.

## Evidencias de los resultados obtenidos

Las evidencias de la práctica se encuentran organizadas en carpetas independientes dentro de `docs/practica-06/evidencias/`, separadas de acuerdo con cada topología.

- **Topología 1:** Capturas de la estructura en GNS3, ejecución del script y comprobación de los comandos.
- **Topología 2:** Capturas de la estructura de la red LAN, ejecución del script y resultados obtenidos.
- **Topología 3:** Capturas de la interconexión de las dos redes, ejecución del script y comprobación de interfaces y tabla de rutas.

Cada carpeta contiene las capturas correspondientes al desarrollo y comprobación de su respectiva topología.

## Conclusión

Mediante esta práctica pudimos ampliar nuestros conocimientos sobre la automatización de dispositivos de red utilizando Python y Telnet. Trabajamos con tres topologías diferentes en GNS3, desarrollando un script para cada una con el propósito de realizar configuraciones y consultas de manera automatizada.

También pudimos comprobar la importancia de verificar la conectividad, revisar las respuestas de los dispositivos y confirmar que los comandos se ejecutaran correctamente. Esta actividad nos permitió comprender cómo la automatización puede facilitar algunas tareas de administración de redes y reducir el trabajo manual.
