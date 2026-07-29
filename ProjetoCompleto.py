carros = [
    {
        "carro": "Ferrari",
        "voltas": [
            {"volta": 1, "tempo_seg": 92.4},
            {"volta": 2, "tempo_seg": 89.7},
            {"volta": 3, "tempo_seg": 91.1},
            {"volta": 4, "tempo_seg": 88.9},
            {"volta": 5, "tempo_seg": 90.5},
        ],
    },
    {
        "carro": "Red Bull",
        "voltas": [
            {"volta": 1, "tempo_seg": 90.8},
            {"volta": 2, "tempo_seg": 88.2},
            {"volta": 3, "tempo_seg": 89.6},
            {"volta": 4, "tempo_seg": 91.0},
            {"volta": 5, "tempo_seg": 87.9},
        ],
    },
    {
        "carro": "Mercedes",
        "voltas": [
            {"volta": 1, "tempo_seg": 93.1},
            {"volta": 2, "tempo_seg": 91.5},
            {"volta": 3, "tempo_seg": 90.2},
            {"volta": 4, "tempo_seg": 92.0},
            {"volta": 5, "tempo_seg": 89.8},
        ],
    },
]


def volta_mais_rapida(voltas):
    return min(voltas, key=lambda v: v["tempo_seg"])


def tempo_medio(voltas):
    return sum(v["tempo_seg"] for v in voltas) / len(voltas)


def voltas_abaixo_da_media(voltas):
    media = tempo_medio(voltas)
    return sum(1 for v in voltas if v["tempo_seg"] < media)

if __name__ == "__main__":
    for carro in carros:
        nome = carro["carro"]
        voltas = carro["voltas"]
        print(f"--- {nome} ---")
        print("Volta mais rápida:", volta_mais_rapida(voltas))
        print("Tempo médio:", tempo_medio(voltas))
        print("Voltas abaixo da média:", voltas_abaixo_da_media(voltas))
        print()
