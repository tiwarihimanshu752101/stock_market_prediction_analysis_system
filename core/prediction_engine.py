import numpy as np

def get_value(x):
    try:
        return float(x)
    except:
        try:
            return float(x.values[0])
        except:
            return 0.0

def predict(df, timeframe="3mo"):
    if df is None or df.empty:
        return "No Data", 0, ["No data available"]

    close_series = df['Close']
    if hasattr(close_series, "values"):
        close_series = close_series.values.flatten()

    last = df.iloc[-1]

    ma_short = get_value(last['MA_short'])
    ma_long = get_value(last['MA_long'])
    rsi = get_value(last['RSI'])

    score = 0
    reasons = []

    # 🎯 TIMEFRAME LOGIC
    if timeframe == "1mo":
        trend_weight = 1
        momentum_weight = 2
    elif timeframe == "3mo":
        trend_weight = 2
        momentum_weight = 1
    else:  # 6mo / 1y
        trend_weight = 3
        momentum_weight = 0.5

    # 🔹 Trend
    if ma_short > ma_long:
        score += trend_weight
        reasons.append("Uptrend")
    else:
        score -= trend_weight
        reasons.append("Downtrend")

    # 🔹 RSI
    if rsi > 70:
        score -= 1
        reasons.append("Overbought")
    elif rsi < 30:
        score += 1
        reasons.append("Oversold")
    else:
        score += 0.5
        reasons.append("Neutral RSI")

    # 🔹 Momentum
    if len(close_series) > 5:
        price_change = (close_series[-1] - close_series[-5]) / close_series[-5]

        if price_change > 0:
            score += momentum_weight
            reasons.append("Positive momentum")
        else:
            score -= momentum_weight
            reasons.append("Negative momentum")

    # 🔹 Volatility
    volatility = np.std(np.diff(close_series) / close_series[:-1])
    if volatility < 0.02:
        score += 0.5
        reasons.append("Low volatility")
    else:
        reasons.append("High volatility")

    # 🔹 FINAL SIGNAL
    if score >= 2:
        signal = "BUY 📈"
    elif score <= -2:
        signal = "SELL 📉"
    else:
        signal = "HOLD ⚖️"

    confidence = min(abs(score) * 20, 100)

    return signal, round(confidence, 2), reasons