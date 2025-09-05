import pandas as pd
import talib

def estrategia(df):
    # Calcular RSI (Relative Strength Index)
    df['RSI'] = talib.RSI(df['close'], timeperiod=14)
    
    # Condição de compra: RSI abaixo de 30 (sobrevendido)
    if df['RSI'].iloc[-1] < 30:
        return "buy"
    # Condição de venda: RSI acima de 70 (sobrecomprado)
    elif df['RSI'].iloc[-1] > 70:
        return "sell"
    else:
        return "wait"
