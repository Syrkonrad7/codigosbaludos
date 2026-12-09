# ============================================================
# Soma de Funções: Consumo de Energia (Equipe 2)
# Disciplina: Lógica de Programação e Algoritmos
# Aluno: [Luiz Basilio da Silva Neto]
# Orientador: Prof. Dr. Alamy Verissimo Júnior
# ============================================================

def consumo_geladeira(t: float) -> float:
    # E1(t) = 100 + 50t -> 100 é o consumo base e 50 é o acréscimo por hora
    return 100 + 50 * t


def consumo_ar_condicionado(t: float) -> float:
    # E2(t) = 200 + 75t -> 200 é o consumo base e 75 é o acréscimo por hora
    return 200 + 75 * t


def consumo_total(t: float) -> float:
    # Soma de funções: (E1 + E2)(t) = E1(t) + E2(t)
    # Os dois aparelhos são avaliados no MESMO instante t
    return consumo_geladeira(t) + consumo_ar_condicionado(t)


def main() -> None:
    horas_por_dia = 24  # um dia completo, em horas

    e1 = consumo_geladeira(horas_por_dia)
    e2 = consumo_ar_condicionado(horas_por_dia)
    total = consumo_total(horas_por_dia)

    print(f"Geladeira (E1) em {horas_por_dia}h .......: {e1:.2f} kWh")
    print(f"Ar-condicionado (E2) em {horas_por_dia}h .: {e2:.2f} kWh")
    print(f"Consumo total em {horas_por_dia}h ........: {total:.2f} kWh")

    # Conferência com a forma simplificada: 300 + 125t
    print(f"Conferência (300 + 125t) .....: {300 + 125 * horas_por_dia:.2f} kWh")


# Só executa se o arquivo for rodado diretamente (não ao ser importado)
if __name__ == "__main__":
    main()