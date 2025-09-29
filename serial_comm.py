# serial_comm.py
# Communication UART entre deux Pico

from machine import UART, Pin
import time

uart = UART(0, baudrate=9600, tx=Pin(0), rx=Pin(1))  # UART0: GPIO0 (TX), GPIO1 (RX)

def send_data(data):
    """Envoie une chaîne de caractères via UART."""
    uart.write(data + "\n")
    print(f"Sent: {data}")

def receive_data():
    """Lit les données reçues via UART."""
    if uart.any():
        data = uart.readline().decode().strip()
        print(f"Received: {data}")
        return data
    return None

# Exemple d'utilisation
if __name__ == "__main__":
    send_data("PWM=75")
    time.sleep(2)
    receive_data()