# Cantina SENAI - Requisitos (regras de negócio)

## RN01 - Compra
O aluno pode comprar um item se o saldo for **maior ou igual** ao preço do item.
Na compra, o saldo diminui o valor do item.
Se o saldo for menor que o preço, o sistema responde: SALDO INSUFICIENTE

## RN02 - Itens e preços

| Item    | Preço   |
|---------|---------|
| suco    | R$ 5,00 |
| salgado | R$ 6,50 |
| bolo    | R$ 4,00 |

Se o item não estiver na lista, o sistema responde: ITEM NÃO EXISTE

## RN03 - Recarga
O valor da recarga deve ser **maior que zero**. O saldo aumenta o valor da recarga.
Se o valor for zero ou negativo, o sistema responde: VALOR INVÁLIDO