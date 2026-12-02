
from telnetlib3.telnetlib import Telnet

HOST = "192.168.72.128"

routers = [
    ("R1", 5000, "192.168.10.1"),
    ("R2", 5002, "192.168.10.2")
]

for nombre, puerto, ip in routers:

    print(f"\nConfigurando {nombre}...")

    with Telnet(HOST, puerto, timeout=15) as tn:

        tn.write(b"\r\n")
        tn.expect([b">", b"#"], timeout=15)

        comandos = [
            "enable",
            "terminal length 0",
            "configure terminal",
            f"hostname {nombre}",
            "interface GigabitEthernet0/0",
            f"ip address {ip} 255.255.255.0",
            "no shutdown",
            "end",
            "show ip interface brief",
            "write memory"
        ]

        for comando in comandos:
            tn.write(comando.encode("ascii") + b"\r\n")
            respuesta = tn.read_until(b"#", timeout=15)
            print(respuesta.decode("ascii", errors="ignore"))

    print(f"Configuracion de {nombre} finalizada")

