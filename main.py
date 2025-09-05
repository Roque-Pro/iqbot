import time
from iqoptionapi.stable_api import IQ_Option
import pandas as pd
import numpy as np
import matplotlib.pyplot as plt
from datetime import datetime
import talib
from estrategia import estrategia  # Importa a função de estratégia do arquivo externo


####C:\Users\roque\Desktop\meu\iqbot\iqoptionapi>

# Parâmetros de configuração
email = "####"
senha = "####"
ativo = "EURUSD-OTC"  # Ativo OTC (em mercado OTC)
expiracao = 1  # Expiração de 1 minuto
quantidade = 1  # Quantidade de contratos
intervalo_analise = 30  # Intervalo de análise em segundos (1 minuto)
velas = 60  # Velas de 1 minuto

# Conectar à IQ Option
def conectar():
    api = IQ_Option(email, senha)
    api.connect()
    
    # Certificando-se que a plataforma está configurada para OTC
    api.change_balance("PRACTICE")  # Mude para "REAL" se for uma conta real

    if api.check_connect():
        print("Conectado com sucesso!")
    else:
        print("Erro ao conectar!")
    return api

# Obter as velas
def obter_velas(api, ativo, tempo=30, quantidade=20):
    try:
        # Requisição para pegar as velas
        response = api.get_candles(ativo, tempo, quantidade, time.time())
        
        # Checando se a resposta é uma lista
        if isinstance(response, list):
            candles = response
        else:
            print(f"Erro inesperado: {response}")
            return pd.DataFrame()
        
        # Lista para armazenar os dados das velas
        candles_data = []
        
        for candle in candles:
            # Tratando cada vela individualmente e extraindo os dados
            try:
                candle_data = {
                    'timestamp': candle.get('from', None),
                    'open': candle.get('open', None),
                    'close': candle.get('close', None),
                    'min': candle.get('min', None),
                    'max': candle.get('max', None),
                    'volume': candle.get('volume', None)
                }
                candles_data.append(candle_data)
            except Exception as e:
                print(f"Erro ao processar vela: {candle}, Erro: {e}")
        
        # Criando o DataFrame
        df = pd.DataFrame(candles_data)
        
        # Convertendo o timestamp para datetime
        df['datetime'] = pd.to_datetime(df['timestamp'], unit='s')
        
        # Definindo o índice como datetime
        df.set_index('datetime', inplace=True)
        
        # Convertendo para tipos float
        df['open'] = df['open'].astype(float)
        df['close'] = df['close'].astype(float)
        df['min'] = df['min'].astype(float)
        df['max'] = df['max'].astype(float)
        df['volume'] = df['volume'].astype(float)
        
        return df
    
    except Exception as e:
        print(f"Erro ao obter velas: {e}")
        return pd.DataFrame()

# Calcular médias móveis
def calcular_sma(df):
    df['SMA50'] = df['close'].rolling(window=50).mean()  # SMA de 50 períodos
    df['SMA200'] = df['close'].rolling(window=200).mean()  # SMA de 200 períodos

# Forçar a estratégia para retornar 'buy' ou 'sell' para teste
def estrategia(df):
    # Adicionando mais prints para monitorar os dados
    print("Dados de velas:", df.tail())  # Imprime as últimas velas
    print("Última SMA50:", df['SMA50'].iloc[-1])  # Imprime a última SMA50
    print("Última SMA200:", df['SMA200'].iloc[-1])  # Imprime a última SMA200
    
    # Teste: Forçando o retorno de 'buy' por alguns momentos
    return "buy"  # Pode ser 'sell' ou 'wait' também para testar diferentes cenários.

# Fazer uma operação
def realizar_operacao(api, ativo, acao):
    print(f"\nOperação recebida: {acao} no ativo {ativo}")
    
    if acao == "buy":
        print(f"Realizando COMPRA no ativo {ativo}...")
        valor_entrada = 100  # Define o valor da entrada (contrato) - você pode alterar isso
        conta = "Demo"  # Pode ser 'Demo' ou 'Real'
        print(f"Valor da entrada: {valor_entrada} USD")
        print(f"Conta de treino: {conta}")
        print(f"Tipo de operação: COMPRA (Call)")
        
        # Verificar se a operação foi realmente realizada
        status, retorno = api.buy(quantidade, ativo, "call", expiracao)  # Executa a compra
        print(f"Status da operação de COMPRA: {status}, Retorno: {retorno}")
    
    elif acao == "sell":
        print(f"Realizando VENDA no ativo {ativo}...")
        valor_entrada = 10  # Define o valor da entrada (contrato) - você pode alterar isso
        conta = "Demo"  # Pode ser 'Demo' ou 'Real'
        print(f"Valor da entrada: {valor_entrada} USD")
        print(f"Conta de treino: {conta}")
        print(f"Tipo de operação: VENDA (Put)")
        
        # Verificar se a operação foi realmente realizada
        status, retorno = api.buy(quantidade, ativo, "put", expiracao)  # Executa a venda
        print(f"Status da operação de VENDA: {status}, Retorno: {retorno}")

# Exibir gráficos
def exibir_grafico(df):
    plt.figure(figsize=(10, 6))
    plt.plot(df.index, df['close'], label='Preço')
    plt.plot(df.index, df['SMA50'], label='SMA50')
    plt.plot(df.index, df['SMA200'], label='SMA200')
    plt.legend(loc='best')
    plt.title(f"Gráfico de {ativo}")
    plt.xticks(rotation=45)
    plt.tight_layout()
    plt.show()

# Função principal
def main():
    api = conectar()
    while True:
        try:
            df = obter_velas(api, ativo, tempo=velas, quantidade=100)
            if df is not None:
                calcular_sma(df)  # Calcula as médias móveis antes de chamar a estratégia
                acao = estrategia(df)  # Chama a estratégia do arquivo externo
                
                print(f"Estratégia retornada: {acao}")
                
                if acao != "wait":
                    print(f"Execução da estratégia: {acao}")
                    realizar_operacao(api, ativo, acao)  # Realiza a operação de compra ou venda
                    exibir_grafico(df)  # Exibe o gráfico para acompanhamento
            
            time.sleep(intervalo_analise)  # Aguardar 1 minuto para próxima análise

        except Exception as e:
            print(f"Erro: {e}")
            time.sleep(60)  # Aguardar 1 minuto e tentar novamente

if __name__ == "__main__":
    main()
