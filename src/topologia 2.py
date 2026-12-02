
import asyncio
import re
import telnetlib3

# Datos de conexion de R1-LAN-P6 en GNS3
HOST = "192.168.152.128"
PORT = 5000  # Sustituir por el puerto real de R1-LAN-P6

PROMPT_RE = re.compile(r"^[A-Za-z0-9_.:/()\-]+[>#]$")


async def read_prompt(reader, timeout=12):
    """Lee la respuesta hasta encontrar el indicador del router."""
    output = ""
    loop = asyncio.get_running_loop()
    deadline = loop.time() + timeout

    while loop.time() < deadline:
        remaining = deadline - loop.time()
        char = await asyncio.wait_for(
            reader.read(1),
            timeout=remaining
        )

        if not char:
            raise ConnectionError("Se cerro la conexion.")

        output += char
        last_line = output.replace("\r", "").split("\n")[-1].strip()

        if PROMPT_RE.fullmatch(last_line):
            # Esperar brevemente por posibles caracteres pendientes
            while True:
                try:
                    extra = await asyncio.wait_for(
                        reader.read(4096),
                        timeout=0.2
                    )
                except asyncio.TimeoutError:
                    break

                if not extra:
                    break

                output += extra

            return output

    raise TimeoutError("El router no respondio a tiempo.")


async def send_command(reader, writer, command):
    """Envia un comando y muestra la respuesta."""
    writer.write(command + "\r\n")
    await writer.drain()

    response = await read_prompt(reader)

    print(f"\n>>> {command}")
    print(response.rstrip())

    return response


async def main():
    writer = None

    try:
        print(f"Conectando a R1-LAN-P6: {HOST}:{PORT}")

        reader, writer = await asyncio.wait_for(
            telnetlib3.open_connection(
                host=HOST,
                port=PORT,
                encoding="ascii"
            ),
            timeout=10
        )

        print("Conexion Telnet establecida.")

        # Obtener el indicador inicial
        writer.write("\r\n")
        await writer.drain()

        prompt = await read_prompt(reader)
        print(prompt.rstrip())

        # Entrar al modo privilegiado si es necesario
        if prompt.rstrip().endswith(">"):
            await send_command(reader, writer, "enable")

        # Configuracion y consultas
        commands = [
            "terminal length 0",
            "configure terminal",
            "hostname R1-LAN-P6",
            "interface GigabitEthernet0/0",
            "description Gateway_LAN",
            "ip address 192.168.20.1 255.255.255.0",
            "no shutdown",
            "end",
            "show ip interface brief",
            "show running-config interface GigabitEthernet0/0"
        ]

        for command in commands:
            await send_command(reader, writer, command)

        print("\nAutomatizacion de la topologia LAN finalizada.")

    except asyncio.TimeoutError:
        print("\nERROR: Tiempo de espera agotado.")

    except (ConnectionError, OSError) as error:
        print(f"\nERROR DE CONEXION: {error}")

    except Exception as error:
        print(f"\nERROR: {error}")

    finally:
        if writer is not None:
            writer.close()


if __name__ == "__main__":
    asyncio.run(main())
