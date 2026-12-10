
from nucleo import NucleoCentral
from pathlib import Path

arquivo = "memoria_persistencia_teste.json"

# Primeira execução: guardar informação
nucleo1 = NucleoCentral(arquivo)

resultado1 = nucleo1.executar(
    "guardar",
    {"chave": "persistencia", "valor": "Memória continua funcionando!"}
)

print("TESTE 1 - GUARDAR")
print(resultado1)

# Segunda execução: criar outro núcleo usando o mesmo arquivo
nucleo2 = NucleoCentral(arquivo)

resultado2 = nucleo2.executar(
    "buscar",
    {"chave": "persistencia"}
)

print("\nTESTE 2 - RECUPERAR APÓS REINICIAR")
print(resultado2)

# Confirmar automaticamente o resultado
assert resultado1["sucesso"] is True
assert resultado2["sucesso"] is True
assert resultado2["resultado"]["valor"] == "Memória continua funcionando!"

print("\nSUCESSO: A memória persistiu entre duas execuções!")
