# ============================================================
# Função Injetora e Sobrejetora: Cadastro de Clientes (Equipe 2)
# Disciplina: Lógica de Programação e Algoritmos
# Aluno: [Luiz Basilio da silva Neto]
# Orientador: Prof. Dr. Alamy Verissimo Júnior
# ============================================================
#
# Ideia matemática:
#   - f: Clientes -> E-mails      deve ser INJETORA
#       (clientes diferentes nunca podem ter o mesmo e-mail)
#   - g: Clientes -> Promoções    deve ser SOBREJETORA
#       (toda promoção oferecida é entregue a pelo menos um cliente)
#       e, além disso, TODO cliente precisa receber uma promoção.

# Lista de promoções disponíveis (o "contradomínio" da função g)
PROMOCOES = [
    "Cupom de 5% de desconto",
    "Cupom de 10% de desconto",
    "Frete grátis + 15% de desconto",
]


# ------------------------------------------------------------
# PARTE 1: Função injetora (e-mails únicos)
# ------------------------------------------------------------

def normalizar_email(email):
    # Remove espaços e põe em minúsculas, pois "Ana@x.com" e "ana@x.com"
    # são o mesmo e-mail e não podem valer como dois cadastros diferentes
    return email.strip().lower()


def email_ja_cadastrado(clientes, email):
    # Percorre os clientes já cadastrados procurando o mesmo e-mail
    for cliente in clientes:
        if cliente["email"] == email:
            return True
    return False


def cadastrar_cliente(clientes, nome, email, compras):
    # Tenta cadastrar um novo cliente; devolve True se conseguiu, False se não
    email = normalizar_email(email)

    # Validação mínima: um e-mail precisa ter "@"
    if "@" not in email:
        print(f"  [ERRO] E-mail inválido: {email}")
        return False

    # Garantia da injetividade: recusa e-mail repetido
    if email_ja_cadastrado(clientes, email):
        print(f"  [RECUSADO] {email} já pertence a outro cliente.")
        return False

    clientes.append({"nome": nome, "email": email, "compras": compras})
    print(f"  [OK] {nome} cadastrado(a) com {email}.")
    return True


def verificar_injetora(clientes):
    # f é injetora se não há e-mails repetidos.
    # Um conjunto (set) descarta repetidos: se o tamanho não mudou, são todos únicos.
    emails = [cliente["email"] for cliente in clientes]
    return len(set(emails)) == len(emails)


# ------------------------------------------------------------
# PARTE 2: Função sobrejetora (promoções por compras)
# ------------------------------------------------------------

def promocao_por_compras(valor_compras):
    # Associa uma promoção ao total comprado.
    # Como o último caso é um "else", NENHUM cliente fica sem promoção.
    if valor_compras < 100:
        return PROMOCOES[0]
    elif valor_compras < 500:
        return PROMOCOES[1]
    else:
        return PROMOCOES[2]


def aplicar_promocoes(clientes):
    # Guarda em cada cliente a promoção correspondente às suas compras
    for cliente in clientes:
        cliente["promocao"] = promocao_por_compras(cliente["compras"])


def verificar_sobrejetora(clientes):
    # g é sobrejetora se TODA promoção da lista foi dada a algum cliente.
    # Comparamos o conjunto de promoções usadas com o conjunto de promoções existentes.
    usadas = {cliente["promocao"] for cliente in clientes}
    return usadas == set(PROMOCOES)


def todos_receberam_promocao(clientes):
    # Confere o requisito do enunciado: nenhum cliente ficou sem promoção
    return all(cliente.get("promocao") for cliente in clientes)


# ------------------------------------------------------------
# PROGRAMA PRINCIPAL
# ------------------------------------------------------------

def main():
    clientes = []

    print("=== CADASTRO DE CLIENTES ===")
    cadastrar_cliente(clientes, "Ana", "ana@email.com", 50.00)
    cadastrar_cliente(clientes, "Bruno", "bruno@email.com", 250.00)
    cadastrar_cliente(clientes, "Carla", "carla@email.com", 800.00)
    # Tentativa proposital de repetir o e-mail da Ana (deve ser recusada)
    cadastrar_cliente(clientes, "Diego", "ANA@email.com", 30.00)

    aplicar_promocoes(clientes)

    print("\n=== PROMOÇÕES ===")
    for cliente in clientes:
        print(f"{cliente['nome']:<6} | compras: R$ {cliente['compras']:>7.2f} "
              f"| {cliente['promocao']}")

    print("\n=== VERIFICAÇÃO DAS PROPRIEDADES ===")
    print("E-mails únicos (injetora) ........:", verificar_injetora(clientes))
    print("Todos têm promoção ...............:", todos_receberam_promocao(clientes))
    print("Todas as promoções usadas (sobrej.):", verificar_sobrejetora(clientes))


# Só executa se o arquivo for rodado diretamente (não ao ser importado)
if __name__ == "__main__":
    main()