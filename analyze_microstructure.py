import pandas as pd
import numpy as np
import matplotlib.pyplot as plt

print("Analisi della microstruttura in corso...")

# 1. Carica i dati generati nel passo precedente
try:
    df = pd.read_csv('nasdaq_ticks.csv')
except FileNotFoundError:
    print("Errore: Non trovo il file 'nasdaq_ticks.csv'. Assicurati di aver eseguito il passo 4!")
    exit()

# 2. Calcolo dello Spread Bid-Ask
df['Spread'] = df['Ask_Price'] - df['Bid_Price']
mean_spread = df['Spread'].mean()

# 3. Calcolo dell'Order Flow Imbalance (OFI)
# L'OFI misura l'impatto dei cambiamenti di prezzo e volume sul book di trading.
ofi = np.zeros(len(df))

for t in range(1, len(df)):
    # Variazioni del prezzo Bid
    if df['Bid_Price'].iloc[t] > df['Bid_Price'].iloc[t-1]:
        delta_v_bid = df['Bid_Size'].iloc[t]
    elif df['Bid_Price'].iloc[t] < df['Bid_Price'].iloc[t-1]:
        delta_v_bid = -df['Bid_Size'].iloc[t-1]
    else:
        delta_v_bid = df['Bid_Size'].iloc[t] - df['Bid_Size'].iloc[t-1]
        
    # Variazioni del prezzo Ask
    if df['Ask_Price'].iloc[t] < df['Ask_Price'].iloc[t-1]:
        delta_v_ask = df['Ask_Size'].iloc[t]
    elif df['Ask_Price'].iloc[t] > df['Ask_Price'].iloc[t-1]:
        delta_v_ask = -df['Ask_Size'].iloc[t-1]
    else:
        delta_v_ask = df['Ask_Size'].iloc[t] - df['Ask_Size'].iloc[t-1]
        
    # La formula dell'OFI combina l'attività sul lato Bid e Ask
    ofi[t] = delta_v_bid - delta_v_ask

df['OFI'] = ofi
df['Cum_OFI'] = df['OFI'].cumsum()

# 4. Stampa dei risultati statistici nel terminale
print("\n" + "="*40)
print("   STATISTICHE MICROSTRUTTURA NASDAQ (NQ)")
print("="*40)
print(f"Numero totale di tick analizzati: {len(df)}")
print(f"Spread Bid-Ask Medio:            {mean_spread:.4f} punti indici")
print(f"OFI Massimo (Pressione BUY):     {df['OFI'].max():.0f}")
print(f"OFI Minimo (Pressione SELL):     {df['OFI'].min():.0f}")
print("="*40 + "\n")

# 5. Generazione del Grafico Elegante
fig, ax1 = plt.subplots(figsize=(12, 6))

# Primo asse (Prezzo del Nasdaq)
color = '#1f77b4'
ax1.set_xlabel('Numero del Tick (Tempo ad Alta Frequenza)')
ax1.set_ylabel('Prezzo Nasdaq (NQ)', color=color)
ax1.plot(df.index, df['Bid_Price'], color=color, alpha=0.6, label='Prezzo (Bid)')
ax1.tick_params(axis='y', labelcolor=color)
ax1.grid(True, linestyle='--', alpha=0.5)

# Secondo asse (OFI Cumulativo)
ax2 = ax1.twinx()  
color = '#ff7f0e'
ax2.set_ylabel('Order Flow Imbalance Cumulativo (OFI)', color=color)
ax2.plot(df.index, df['Cum_OFI'], color=color, linewidth=1.5, label='OFI Cumulativo')
ax2.tick_params(axis='y', labelcolor=color)

plt.title('Nasdaq Futures: Relazione tra Prezzo e Order Flow Imbalance (OFI)')
fig.tight_layout()

# Salva il grafico
plt.savefig('ofi_chart.png', dpi=300)
print("Grafico salvato con successo come 'ofi_chart.png'!")