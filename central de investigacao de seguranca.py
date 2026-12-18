# SISTEMA SENTINELA

# primeira função criada
def exibir_alerta():
    print("\nATENÇÃO: Atividade suspeita detectada!")
    print("\nIniciando analise de segurança ... ... ...")
exibir_alerta()

# segunda função criada
def verificar_servidor():
    print("\nVerificando servidor principal ... ... ...")
    print("\nAnalisando disponibilidade ... ... ...")
verificar_servidor()

# Criando uma função com parâmetro padrão.
def registrar_incidente(incidente, gravidade="baixo"):
    print(f"\nIncidente registrado: {incidente}")
    print(f"Gravidade: {gravidade}")

# Chamando a função sem informar a gravidade.
registrar_incidente("Falha no servidor principal")

# Chamando a função informando uma gravidade diferente.
registrar_incidente("Tentativa de invasão", "Alto")
registrar_incidente("Servidor indisponível")

# terceira função criada que executa as outras funções que foram criadas
def iniciar_sistema():
    exibir_alerta()
    verificar_servidor()
    registrar_incidente("Falha no servidor principal") #- Passar informações para uma função.
    registrar_incidente("Tentativa de acesso não autorizado")
    registrar_incidente("Servidor indisponível")

# inica o siste
iniciar_sistema()

def identificar_risco():
    nivel = 90
    return nivel #return armazena a variavel

resultado = identificar_risco()

# Criando uma função com parâmetros e retorno (return).
def calcular_media(cpu, memoria):

    media = (cpu + memoria) / 2

    return media #return devolve o valor calculado pela função.

# Chamando a função e passando informações (argumentos).
resultado = calcular_media(85, 70)

print(resultado) #print mostra o valor da variável no terminal.

# Criando uma variável com o uso da CPU.
cpu = 85

# Verificando se o uso da CPU é maior que 80.
if cpu > 80:
    print("ALERTA: Uso elevado da CPU!")
elif cpu > 50:
    print("ATENÇÃo: CPU elevada!")
else:
    print("CPU normal!") # Exibe a mensagem quando a condição for falsa.


# Criando uma variável com o código de acesso.
codigo_acesso = 2026

# Verificando se o código informado é igual a 2026.
if codigo_acesso == 2026:
    print("Acesso autorizado ao SENTINELA!")
else:
    print("Acesso negado!")

status_servidor = "offline"

if status_servidor != "online":
    print("ALERTA: Servidor indisponível!")
else:
    print("Servidor funcionando normalmente!")

# armazenando o uso da CPU
cpu = 80

if cpu >= 80:
    print("ALERTA: Uso crítico da CPU!")
else:
    print("CPU dentro dos limites!")

# armazenamento da memoria

memoria = 40

if memoria <= 50:
    print("Memória dentro dos limites!")
else:
    print("ATENÇÃO: Uso elevado de memória!")