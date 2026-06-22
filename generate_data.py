import pandas as pd
import numpy as np
from datetime import datetime, timedelta

print("Generazione dati in corso...")

# 1. Configurazione parametri per simulare il Nasdaq (NQ)
np.random.seed(42)
n_rows = 5000
start_time = datetime(2026, 6, 22, 15, 30, 0) # Apertura mercato USA
current_price = 19500.00 # Prezzo fittizio del Nasdaq

timestamps = []
bid_prices = []
ask_prices = []
bid_sizes = []
ask_sizes = []
trade_prices = []
trade_sizes = []

# 2. Loop per generare i finti movimenti ad alta frequenza (Tick-by-Tick)
for i in range(n_rows):
    # Avanzamento di millisecondi casuali
    start_time += timedelta(milliseconds=int(np.random.randint(10, 500)))
    timestamps.append(start_time)
    
    # Il prezzo si muove di pochissimo (un 'tick' minimo del Nasdaq è 0.25)
    change = np.random.choice([-0.25, 0.0, 0.25], p=[0.35, 0.30, 0.35])
    current_price += change
    
    # Lo spread (distanza tra acquisto e vendita) oscilla tra 0.25 e 0.50
    current_spread = np.random.choice([0.25, 0.50])
    
    bid = current_price - (current_spread / 2)
    ask = current_price + (current_spread / 2)
    
    bid_prices.append(bid)
    ask_prices.append(ask)
    
    # Volumi finti sul book
    bid_sizes.append(np.random.randint(1, 20))
    ask_sizes.append(np.random.randint(1, 20))
    
    # Simuliamo se è avvenuto un vero scambio (Trade)
    if np.random.rand() > 0.4:
        trade_prices.append(np.random.choice([bid, ask]))
        trade_sizes.append(np.random.randint(1, 10))
    else:
        trade_prices.append(np.nan) # Nessuno scambio in questo istante
        trade_sizes.append(np.nan)

# 3. Creazione della tabella dei dati
df = pd.DataFrame({
    'Timestamp': timestamps,
    'Bid_Price': bid_prices,
    'Ask_Price': ask_prices,
    'Bid_Size': bid_sizes,
    'Ask_Size': ask_sizes,
    'Trade_Price': trade_prices,
    'Trade_Size': trade_sizes
})

# Salva in un file CSV
df.to_csv('nasdaq_ticks.csv', index=False)
print("Fatto! Il file 'nasdaq_ticks.csv' è stato creato con successo!")