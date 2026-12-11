from nucleo import NucleoCentral

cerebro = NucleoCentral("memoria_teste_inteligencia.json")

print("TESTE 1 - MENSAGEM NORMAL")
normal = cerebro.executar(
    "analisar_mensagem",
    {"mensagem": "Oi, tudo bem? Podemos conversar amanhã."}
)
print(normal)

print("\nTESTE 2 - MENSAGEM SUSPEITA")
suspeita = cerebro.executar(
    "analisar_mensagem",
    {"mensagem": "Sua conta foi bloqueada! Ação imediata para evitar perder seus dados!"}
)
print(suspeita)

print("\nTESTE 3 - MENSAGEM VAZIA")
vazia = cerebro.executar(
    "analisar_mensagem",
    {"mensagem": ""}
)
print(vazia)

assert normal["sucesso"] is True
assert suspeita["sucesso"] is True
assert vazia["sucesso"] is False

print("\nSUCESSO: OS TRÊS TESTES FORAM EXECUTADOS!")
