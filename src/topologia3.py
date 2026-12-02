
from telnetlib3.telnetlib import Telnet

HOST = "192.168.72.128"
PORT = 5000

with Telnet(HOST, PORT, timeout=15) as tn:

    tn.write(b"\r\n")
    tn.expect([b">", b"#"], timeout=15)

    comandos = [
        "enable",
        "terminal length 0",
        "configure terminal",
        "hostname R1",
        "interface GigabitEthernet0/0",
        "ip address 192.168.20.1 255.255.255.0",
        "no shutdown",
        "exit",
        "interface GigabitEthernet0/1",
        "ip address 192.168.30.1 255.255.255.0",
        "no shutdown",
        "end",
        "show ip interface brief",
        "show ip route",
        "write memory"
    ]

    for comando in comandos:
        tn.write(comando.encode("ascii") + b"\r\n")
        respuesta = tn.read_until(b"#", timeout=15)
        print(respuesta.decode("ascii", errors="ignore"))

print("Configuracion finalizada")
