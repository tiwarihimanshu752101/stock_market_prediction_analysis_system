def add_indicators(df):
    df = df.copy()

    length = len(df)

    # 🔹 Dynamic Moving Averages
    if length >= 200:
        df['MA_short'] = df['Close'].rolling(50).mean()
        df['MA_long'] = df['Close'].rolling(200).mean()
    elif length >= 50:
        df['MA_short'] = df['Close'].rolling(20).mean()
        df['MA_long'] = df['Close'].rolling(50).mean()
    else:
        df['MA_short'] = df['Close'].rolling(5).mean()
        df['MA_long'] = df['Close'].rolling(10).mean()

    # 🔹 RSI
    delta = df['Close'].diff()
    gain = delta.clip(lower=0)
    loss = -delta.clip(upper=0)

    avg_gain = gain.rolling(14).mean()
    avg_loss = loss.rolling(14).mean()

    rs = avg_gain / (avg_loss + 1e-9)
    df['RSI'] = 100 - (100 / (1 + rs))

    # ✅ FIXED LINE (NEW)
    return df.bfill()