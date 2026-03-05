def calcular_imposto_renda():
    salario_anual = float(input("Informe o seu salário anual: "))
    despesas_saude = float(input("Informe o valor total de despesas com saúde no ano: "))
    despesas_educacao = float(input("Informe o valor total de despesas com educação no ano: "))
    total_dependentes = int(input("Informe o número total de dependentes: "))

    # Cálculo da base de cálculo
    base_calculo = salario_anual - (despesas_saude + despesas_educacao)
    base_calculo -= total_dependentes * 2194.24  # Dedução por dependente em 2023

    # Definição da alíquota
    if base_calculo <= 22847.76:
        aliquota = 0.0
        deducao = 0.0
    elif base_calculo <= 33919.80:
        aliquota = 0.075
        deducao = 1713.58
    elif base_calculo <= 45012.60:
        aliquota = 0.15
        deducao = 4257.57
    elif base_calculo <= 55976.16:
        aliquota = 0.225
        deducao = 7633.51
    else:
        aliquota = 0.275
        deducao = 10432.32

    imposto_devido = base_calculo * aliquota - deducao

    if imposto_devido < 0:
        imposto_devido = 0

    print("Imposto de Renda devido: R$", round(imposto_devido, 2))


calcular_imposto_renda()