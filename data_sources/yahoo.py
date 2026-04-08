import yfinance as yf

def get_yahoo_returns(ticker):
    try:
        data = yf.Ticker(ticker).history(period="ytd")
        if data.empty:
            return "N/D"
        return round((data["Close"].iloc[-1] / data["Close"].iloc[0] - 1) * 100, 2)
    except:
        return "N/D"
