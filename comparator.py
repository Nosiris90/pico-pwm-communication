# comparator.py
# Compare la valeur PWM souhaitée et mesurée

def compare_pwm(desired, measured):
    """Compare deux valeurs PWM et affiche la différence."""
    diff = abs(desired - measured)
    print(f"Différence PWM: {diff:.2f}%")
    return diff

# Exemple d'utilisation
if __name__ == "__main__":
    compare_pwm(75.0, 72.3)