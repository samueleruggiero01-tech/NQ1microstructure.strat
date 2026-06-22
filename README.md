# Nasdaq Futures Market Microstructure: Order Flow Imbalance (OFI) Analysis

This repository contains a high-frequency quantitative research project focused on Market Microstructure for Nasdaq-100 Futures ($NQ$). The core objective is to model and analyze the short-term relationship between price movements and the order book dynamics using the Order Flow Imbalance (OFI) metric.

---

## 📈 Theoretical Framework

In electronic limit order markets, prices move due to mechanical imbalances between supply and demand. The Order Flow Imbalance (OFI) is a powerful metric that aggregates information from both price changes and volume shifts at the best Bid and Ask levels. 

For any given tick interval $t$, the net order flow on the Bid side ($\Delta V_{Bid, t}$) and Ask side ($\Delta V_{Ask, t}$) is mathematically defined as:

$$
\Delta V_{Bid, t} = 
\begin{cases} 
V_{Bid, t}, & \text{if } P_{Bid, t} > P_{Bid, t-1} \\ 
-V_{Bid, t-1}, & \text{if } P_{Bid, t} < P_{Bid, t-1} \\
V_{Bid, t} - V_{Bid, t-1}, & \text{if } P_{Bid, t} = P_{Bid, t-1}
\end{cases}
$$

$$
\Delta V_{Ask, t} = 
\begin{cases} 
V_{Ask, t}, & \text{if } P_{Ask, t} < P_{Ask, t-1} \\ 
-V_{Ask, t-1}, & \text{if } P_{Ask, t} > P_{Ask, t-1} \\
V_{Ask, t} - V_{Ask, t-1}, & \text{if } P_{Ask, t} = P_{Ask, t-1}
\end{cases}
$$

Where $P$ represents the price and $V$ represents the size (volume). The total OFI at tick $t$ is computed as:

$$
OFI_t = \Delta V_{Bid, t} - \Delta V_{Ask, t}
$$

*   A positive OFI ($OFI_t > 0$) implies an influx of buying pressure (demand absorption).
*   A negative OFI ($OFI_t < 0$) implies an influx of selling pressure (supply absorption).

---

## 🛠️ Project Structure & Architecture

The project is structured in a modular framework suitable for systematic trading research:

*   generate_data.py: A Python script simulating ultra-realistic L2 order book data (Tick-by-Tick) for Nasdaq Futures, modeling realistic bid-ask bounce and spread dynamics.
*   analyze_microstructure.py: The computational engine that processes raw tick data, computes the mathematical OFI framework, and extracts statistical properties.
*   ofi_chart.png: Visual output displaying the strong empirical correlation between the Cumulative OFI and the underlying asset price path.
*   nasdaq_ticks.csv: Raw tick dataset (automatically generated locally).

---

## 📊 Empirical Results & Key Findings

Running the analytical script yields the following microstructure statistics:

*   Average Bid-Ask Spread: Highly stable around the minimum tick increment, capturing institutional market liquidity.
*   Information Incorporation: Cumulative OFI acts as a leading indicator for short-term price discovery, verifying that order flow precedes price adjustments at high frequencies.

### Graphical Output
Below is the generated visualization mapping Nasdaq price action against the cumulative order flow pressure:

![Order Flow Imbalance Chart](ofi_chart.png)

---

## 💻 How to Run the Project

1. Clone the repository and install dependencies:
`bash
   pip install pandas matplotlib