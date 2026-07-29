carros = [
    {"modelo": "Corolla", "potencia": 132, "peso_kg": 1300},
    {"modelo": "Civic", "potencia": 155, "peso_kg": 1330},
    {"modelo": "Onix", "potencia": 116, "peso_kg": 1100},
    {"modelo": "Mustang GT", "potencia": 460, "peso_kg": 1730},
    {"modelo": "Fusca", "potencia": 44, "peso_kg": 810},
]

def calcular_peso_potencia(carro):
    return carro["peso_kg"] / carro["potencia"]

def melhor_relacao_peso_potencia(lista_carros):
    return min(lista_carros, key=calcular_peso_potencia)

melhor = melhor_relacao_peso_potencia(carros)
print(f"O carro com a melhor relação peso/potência é o {melhor['modelo']} "
      f"({calcular_peso_potencia(melhor):.2f} kg/cv)")
