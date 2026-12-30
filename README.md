# Pêndulo simples não linear com Arduino | Nonlinear pendulum with Arduino

[![DOI do artigo](https://zenodo.org/badge/DOI/10.5281/zenodo.14197568.svg)](https://doi.org/10.5281/zenodo.14197568)

**Código de aquisição experimental associado ao artigo** *Solução Teórica para o Período do Pêndulo Simples Não-Linear e Aferição Experimental Utilizando o Arduino*, publicado na **Revista Brasileira de Física**, v. 4, n. 3, em 21 de novembro de 2024.

**Artigo completo (acesso aberto):** https://doi.org/10.5281/zenodo.14197568

## Português

### Sobre o projeto

Desenvolvido no Instituto Federal de Educação, Ciência e Tecnologia do Amazonas (IFAM), Campus Presidente Figueiredo, o trabalho investiga experimentalmente a dependência do período do pêndulo simples com a amplitude de lançamento e o comprimento do fio. O aparato utiliza dois sensores infravermelhos e uma placa Arduino Mega, controlada por Python, para registrar os intervalos de tempo e confrontar as medidas com as previsões teóricas nos regimes linear e não linear, inclusive para amplitudes de até 90°.

### Materiais

- Arduino Mega (ATmega2560) e cabo USB;
- dois módulos de rastreamento de linha KY-033/TCRT5000;
- protoboard, jumpers, suporte, fio, massa e transferidor;
- computador com Python 3 e Arduino IDE.

### Como executar

1. Consulte o esquema do circuito (Figura 1) e o procedimento experimental (Seção 2) do artigo. As entradas digitais dos sensores são os pinos **11** e **10**, conforme o programa. Posicione os sensores em configuração de photogate e evite iluminação externa intensa.
2. Na Arduino IDE, abra **Arquivo > Exemplos > Firmata > StandardFirmata**, selecione a placa e a porta serial correspondentes e envie o firmware para o Arduino.
3. Instale a biblioteca [pyFirmata](https://github.com/tino/pyFirmata):

   ```bash
   python3 -m pip install pyfirmata
   ```

4. Baixe o arquivo `PendullumArduino.py`. Ajuste a porta serial configurada em `ArduinoMega("/dev/ttyUSB0")` à porta utilizada pelo seu equipamento (por exemplo, `/dev/ttyACM0` no Linux ou `COM3` no Windows).
5. Execute no terminal, no diretório do arquivo:

   ```bash
   python3 PendullumArduino.py
   ```

O programa registra uma passagem quando os dois sensores apresentam o estado esperado e calcula o período pela diferença temporal entre passagens alternadas. Por padrão, são registradas dez medidas de período. Os resultados são gravados em `Medidas_do_Experimento.dat` (colunas: medida, tempo total e período, em segundos). **O arquivo de saída é sobrescrito** a cada execução; salve os resultados de cada ensaio antes de iniciar outro.

O código da aquisição foi preservado conforme publicado no apêndice do artigo. A montagem, a calibração e o tratamento estatístico são descritos na publicação. A resolução numérica dos valores gravados não substitui a avaliação experimental das incertezas.

## English

### About this project

This repository accompanies the paper *Theoretical Solution for the Period of a Simple Nonlinear Pendulum and Experimental Measurement Using Arduino*, developed at IFAM, Presidente Figueiredo Campus, Brazil. The experiment investigates the period of a simple pendulum as a function of its initial amplitude and string length. An Arduino Mega and two infrared sensors connected to a Python program record periods and allow comparison with linear and nonlinear theoretical predictions, for amplitudes up to 90°.

### Running the experiment

1. Follow the circuit diagram (Figure 1) and experimental procedure (Section 2) in the paper. Connect the KY-033/TCRT5000 modules as specified, with digital inputs **11** and **10**, and avoid strong ambient light.
2. Upload **StandardFirmata** from the Arduino IDE (File > Examples > Firmata).
3. Install [pyFirmata](https://github.com/tino/pyFirmata) with `python3 -m pip install pyfirmata`.
4. Adjust the serial port in `PendullumArduino.py` to match your board, then run `python3 PendullumArduino.py`.

The original acquisition script records ten period measurements by default and writes the results (measurement number, total elapsed time and period in seconds) to `Medidas_do_Experimento.dat`. The output file is overwritten on every run. Refer to the article for experimental design, calibration and data analysis.

## Autoria / Authors

**Artigo / Paper**
- Jéssica Coimbra de Oliveira
- Raffael Costa de Figueiredo Pinto
- Thiago Freire de Oliveira
- Clarice de Souza

**Código / Acquisition code:** Raffael Costa de Figueiredo Pinto e Thiago Freire de Oliveira (conforme identificação no código original).

## Como citar / Citation

OLIVEIRA, J. C.; PINTO, R. C. F.; OLIVEIRA, T. F.; SOUZA, C. Solução Teórica para o Período do Pêndulo Simples Não-Linear e Aferição Experimental Utilizando o Arduino. *Revista Brasileira de Física*, v. 4, n. 3, 2024. DOI: [10.5281/zenodo.14197568](https://doi.org/10.5281/zenodo.14197568).

Para reutilização do material, consulte os termos da publicação original e atribua os devidos créditos aos autores. / For reuse, consult the terms of the original publication and credit the authors.
