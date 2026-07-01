''''''





''''''


prato_dia = {}

"segunda-feira" "virada a paulista",
"terca-feira"  "strogonoff",
"quarta-feira"  "bife a parmegiana",
"quinta-feira"  "frango a passarinho",
"sexta-feira"  "peixe frito",
"sabado"  "feijoada"
"domingo"  "churrasco"

dia_escolhido = input("Digite um dia da semana para saber o menu:").lower()

if dia_escolhido in prato_dia:
    comida = prato_dia[dia_escolhido]
    print(f"no {dia_escolhido}, o dia e de comer: {comida}!")
else:
    print("Desculpe, nao temos esse dia no nosso cardapio.")    