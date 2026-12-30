'''
PROJETO DE MEDIDA DO PERIODO DE UM PENDULO COM ARDUINO
AUTORES: Raffael Costa de Figueiredo Pinto
         Thiago Freire de Oliveira
'''
from pyfirmata import util, ArduinoMega
#import matplotlib.pyplot as plt
#import subprocess as sub
import time

Mega = ArduinoMega("/dev/ttyUSB0")
ut   = util.Iterator(Mega)
ut.start()
t0   = 0        # instante inicial
t1   = 0        # instante penultimo
t2   = 0        # instante ultimo
t3   = 0        # instante atual
sensor1 = Mega.get_pin("d:11:i") # fio preto
sensor2 = Mega.get_pin("d:10:i") # fio laranja
n    = 0        # contador do loop while
dados = open(file = "Medidas_do_Experimento.dat", mode = "w")
dados.write("Medida\t" + "Tempo total\t"+"Periodo"+"\n")
estado0 = True  # Essa variavel fara com que os dados do periodo so sejam calculados se ela for verdadeira
medidaInicial = False     # Essa variavel iniciara o cronometro na primeira interrupcao nos sensores
while n-2 < 10:
    # VARIAVEIS DE ESTADO DOS SENSORES.
    # COM A CONDICAO DE REDUNDANCIA OS DOIS SENSORES DEVEM TER A MESMA LEITURA
    leitura1 = sensor1.read()   # variavel do estado do sensor 1
    leitura2 = sensor2.read()   # variavel do estado do sensor 2
    # INICIO DAS LEITURAS
    # A VARIAVEL estado0 FARA COM QUE O TEMPO SO SEJA REGISTRADO QUANDO ELA FOR VERDADEIRA
    # ESSA CONDICAO EVITA A LEITURA DE TEMPOS MULTIPLOS EM UMA MESMA PASSAGEM DO CORPO DO PENDULO
    # AO FINAL DA PASSAGEM DO PENDULO, QUANDO AMBOS SENSORES REGISTRAM FALSO, A VARIAVEL estado0 MUDA 
    if(leitura1 == True and leitura2 == True and estado0 == True): # condicao de redundancia. Os dois sensores devem ler a mesma coisa
        estado0 = False     # Assim que um instante e registrado, essa variavel muda para falso a fim de ignorar os sensores e nao registrar tempos
        if(medidaInicial == False): # Se a medida inicial ainda nao foi feita entao nao temos ainda o instante inicial, t0
            t0 = time.time()        # Registro do instante inicial
            medidaInicial = True    # Essa variavel muda definitivamente para verdadeiro depois de registrar o instante inicial
        if(n > 1):                  # Se n>1 entao trata-se da terceira interrupcao nos sensores
            t1 = t2                 # A partir daqui passamos a guardar em t1 os valores de t2 (instante passado)
        if(n > 0):                  # Se n>0 entao trata-se da segunda interrupcao nos sensores
            t2 = t3                 # A partir daqui a o valor antigo de t3 passa para a variavel t2
        t3 = time.time()            # Nesse ponto o valor de t3 e atualizado
        m1 = t3 - t0                # O intervalo de tempo m1 e o tempo total desde a ativacao do cronometro em t0
        if(n > 1):                  # A partir da segunda interrupcao e possivel calcular o periodo
            m2 = t3 - t1            # O ultimo instante (t3) atual menos o antepenultimo instante (t1) e igual ao periodo 
        if(n > 1):                  # Apos o calculo do periodo o mesmo e adicionado
            dados.write(str(n-1)+"\t"+str(m1)+"\t"+str(m2)+"\n")       # Grava os dados no arquivo
            print("Medida :"+str(n-1)+"\t"+"Tempo total: "+str(m1)+"\tPeriodo: "+str(m2)+"\n")  # Exibe os dados na tela
        n += 1                      # Incrementa o contador de loop
    elif(leitura1 == False and leitura2 == False and estado0 == False): # Se sensores nao leem nada e o pendulo passou por completo
        estado0 = True              # Quando nao le nada nos sensores e ja aferiu um instante
dados.close()                       # Fecha o arquivo