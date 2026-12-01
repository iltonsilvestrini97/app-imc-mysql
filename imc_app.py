from database import inserir_avaliacao, listar_avaliacoes


def calcular_imc(peso_kg: float, altura_m: float) -> float:
    return round(peso_kg / (altura_m ** 2), 2)


def classificar_imc(imc: float) -> str:
    if imc < 18.5:
        return "Abaixo do peso"
    if imc < 25.0:
        return "Peso normal"
    if imc < 30.0:
        return "Sobrepeso"
    if imc < 35.0:
        return "Obesidade grau I"
    if imc < 40.0:
        return "Obesidade grau II"
    return "Obesidade grau III"


def ler_float_positivo(mensagem: str) -> float:
    while True:
        entrada = input(mensagem).strip().replace(",", ".")
        try:
            valor = float(entrada)
            if valor <= 0:
                print("Digite um valor maior que zero.")
                continue
            return valor
        except ValueError:
            print("Entrada inválida. Digite um número válido (ex.: 1.75 ou 80.5).")


def registrar_paciente() -> None:
    nome = input("Nome do paciente: ").strip()
    while not nome:
        print("O nome não pode ficar em branco.")
        nome = input("Nome do paciente: ").strip()

    peso = ler_float_positivo("Peso (kg): ")
    altura = ler_float_positivo("Altura (m, ex.: 1.75): ")

    imc = calcular_imc(peso, altura)
    classificacao = classificar_imc(imc)

    inserir_avaliacao(nome, peso, altura, imc, classificacao)
    print(f"\nAvaliação registrada! Paciente: {nome} | IMC: {imc:.2f} | Classificação: {classificacao}\n")


def consultar_pacientes() -> None:
    registros = listar_avaliacoes()
    if not registros:
        print("\nNenhum registro encontrado no banco de dados.\n")
        return

    print("\n--- Histórico de Avaliações de IMC ---")
    for id_reg, nome, peso, altura, imc, classificacao, criado_em in registros:
        print(
            f"#{id_reg} | {nome} | Peso: {peso} kg | Altura: {altura} m | "
            f"IMC: {imc} | {classificacao} | Data: {criado_em}"
        )
    print()


def menu() -> None:
    while True:
        print("=== Calculadora de IMC com MySQL ===")
        print("1 - Calcular e salvar IMC de um paciente")
        print("2 - Consultar avaliações salvas")
        print("0 - Sair")
        opcao = input("Escolha uma opção: ").strip()

        if opcao == "1":
            try:
                registrar_paciente()
            except RuntimeError as erro:
                print(f"\n{erro}\n")
        elif opcao == "2":
            try:
                consultar_pacientes()
            except RuntimeError as erro:
                print(f"\n{erro}\n")
        elif opcao == "0":
            print("Encerrando...")
            break
        else:
            print("Opção inválida. Tente novamente.\n")


if __name__ == "__main__":
    menu()