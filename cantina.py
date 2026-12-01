# Cantina.py

# ==========================================================
#  CANTINA SENAI - versão 1.0
#  Código entregue pela equipe de desenvolvimento.
#  Seu trabalho é TESTAR e REGISTRAR os defeitos.
# ==========================================================
 
PRECOS = {"suco": 5.0, "salgado": 6.5, "bolo": 4.0}
 
 
def comprar(saldo, item):
        if item not in PRECOS:
            return "ITEM NÃO EXISTE"
        preco = PRECOS[item]
        if saldo >= preco:
            return saldo - preco
        return "SALDO INSUFICIENTE"
    
    
def recarregar(saldo, valor):
    if valor <= 0:
         return saldo + valor