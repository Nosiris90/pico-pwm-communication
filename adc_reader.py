# adc_reader.py
# Lit la tension analogique filtrée en entrée via l'ADC

from machine import ADC, Pin
import time

adc = ADC(Pin(26))  # GPIO26 = ADC0

def read_voltage():
    """Retourne la tension analogique en volts."""
    raw = adc.read_u16()
    voltage = raw * 3.3 / 65535
    print(f"ADC voltage: {voltage:.2f} V")
    return voltage

# Exemple d'utilisation
if __name__ == "__main__":
    while True:
        read_voltage()
        time.sleep(1)