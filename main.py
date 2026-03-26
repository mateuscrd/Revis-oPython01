#ATIVIDADE 1: Refatoração com DRY (Don't Repeat Yourself)

# A) Criação da função com parâmetro padrão
def gerar_fatura(mensalidade, taxa_imposto=8):
    valor_imposto = mensalidade * (taxa_imposto / 100)
    valor_final = mensalidade + valor_imposto
    print(f"Valor da fatura: R$ {valor_final:.2f}")

# B) Chamada para o user1 (taxa padrão de 8%)
# Como o padrão é 8, não precisamos passar o segundo argumento.
gerar_fatura(45.90)

# C) Chamada para o user2 (taxa específica de 12%)
gerar_fatura(45.90, 12)

# ATIVIDADE 2: Manipulação de Dicionários

# Dicionário fornecido no exercício
status_pedidos = {
    "PED-1001": "entregue",
    "PED-1002": "em_transito",
    "PED-1003": "em_transito",
    "PED-1004": "cancelado",
    "PED-1005": "entregue",
    "PED-1006": "em_transito"
}

# A) e B) Criação da função com laço de repetição e retorno
def contar_pedidos_em_transito(dicionario):
    total = 0
    # Iteramos apenas pelos valores do dicionário
    for status in dicionario.values():
        if status == "em_transito":
            total += 1
    return total

# C) Chamada da função e impressão do resultado
quantidade_em_transito = contar_pedidos_em_transito(status_pedidos)
print(quantidade_em_transito)