# pwm_generator.py
# Génère un signal PWM sur une broche du Raspberry Pi Pico

from machine import Pin, PWM
import time

# Configuration de la broche PWM
pwm_pin = PWM(Pin(15))  # GPIO15
pwm_pin.freq(1000)      # Fréquence de 1 kHz

def set_duty_cycle(percent):
    """Définit le rapport cyclique en pourcentage (0 à 100)."""
    duty_u16 = int(percent * 65535 / 100)
    pwm_pin.duty_u16(duty_u16)
    print(f"PWM duty cycle set to {percent}%")

# Exemple d'utilisation
if __name__ == "__main__":
    for dc in range(0, 101, 10):
        set_duty_cycle(dc)
        time.sleep(1)