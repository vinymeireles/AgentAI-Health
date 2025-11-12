# ==========================================================
# health_tools.py
# Ferramentas auxiliares — futuras integrações
# ==========================================================

import math

def calcular_imc(peso, altura_cm):
    """Calcula o IMC (Índice de Massa Corporal)."""
    altura_m = altura_cm / 100
    return round(peso / (altura_m ** 2), 2)

def classificar_imc(imc):
    if imc < 18.5:
        return "Abaixo do peso"
    elif imc < 25:
        return "Peso normal"
    elif imc < 30:
        return "Sobrepeso"
    elif imc < 35:
        return "Obesidade Grau I"
    elif imc < 40:
        return "Obesidade Grau II"
    else:
        return "Obesidade Grau III"
