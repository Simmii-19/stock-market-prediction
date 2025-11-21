import yfinance as yf
import pandas as pd
import re
from datetime import datetime, timedelta
from textblob import TextBlob

class StockChatbot:
    def __init__(self, prediction_model):
        self.model = prediction_model
        self.stock_data_cache = {}

    def process_message(self, message):
        original_message = message
        message_clean = message.lower().strip()
        sentiment = self.analyze_sentiment(message)

        # Educational queries
        if self.is_educational_query(message_clean):
            return self.handle_education(message_clean)

        # Extract stock symbol if available
        symbol = self.extract_stock_symbol(original_message)
        if not symbol:
            return "Please specify a stock ticker symbol (e.g., AAPL, MSFT) or ask a general investment question."

        if any(word in message_clean for word in ['predict', 'forecast', 'tomorrow', 'next week']):
            return self.handle_prediction_request(symbol)
        elif any(word in message_clean for word in ['price', 'current', 'today']):
            return self.handle_current_price_request(symbol)
        elif any(word in message_clean for word in ['history', 'chart', 'graph']):
            return self.handle_historical_request(symbol)
        else:
            return self.handle_general_info(symbol, sentiment)

    def is_educational_query(self, text):
        keywords = [
            "stock", "define", "explain", "how to invest", "investment tips", "hello", "buy","investing","difference",
            "market", "long-term investment", "mutual fund", "etf", "portfolio","work?","money","long-term vs short-term investing"," go up and down"
        ]
        return any(kw in text for kw in keywords)

    def extract_stock_symbol(self, text):
        possible_symbols = re.findall(r'\b[A-Z]{1,5}\b', text.upper())
        known_bad = {"WHAT", "IS", "STOCK", "SHOW", "TELL", "PRICE", "DEFINE", "EXPLAIN", "CURRENT", "MARKET"}

        for symbol in possible_symbols:
            if symbol not in known_bad and symbol.isalpha():
                return symbol
        return None

    def analyze_sentiment(self, text):
        analysis = TextBlob(text)
        return analysis.sentiment.polarity

    def handle_prediction_request(self, symbol):
        try:
            data = self.get_stock_data(symbol, period="1d")
            if data.empty:
                return f"Could not fetch data for {symbol}. Please check the ticker symbol."

            features = data[['Open', 'High', 'Low', 'Close', 'Volume']]
            prediction = self.model.predict(features)
            return f"Predicted next closing price for {symbol}: ${prediction[0]:.2f}"
        except Exception as e:
            return f"Sorry, I couldn't make a prediction for {symbol}. Error: {str(e)}"

    def handle_current_price_request(self, symbol):
        try:
            data = yf.download(symbol, period="1d")
            if data.empty:
                return f"Could not fetch current price for {symbol}. Please check the ticker symbol."
            return f"Current {symbol} price: ${data['Close'].iloc[-1]:.2f}"
        except Exception as e:
            return f"Sorry, I couldn't fetch the price for {symbol}. Error: {str(e)}"

    def handle_historical_request(self, symbol):
        return f"Here's the link to historical data for {symbol}: /graph/{symbol}"

    def handle_general_info(self, symbol, sentiment):
        try:
            stock = yf.Ticker(symbol)
            info = stock.info
            name = info.get('longName', symbol)
            sector = info.get('sector', 'unknown sector')
            current_price = info.get('currentPrice', 'unknown price')

            sentiment_msg = "neutral"
            if sentiment > 0.2:
                sentiment_msg = "positive"
            elif sentiment < -0.2:
                sentiment_msg = "negative"

            return (f"{name} ({symbol}) is a {sector} company. "
                    f"Current price: ${current_price}. "
                    f"Market sentiment appears {sentiment_msg}.")
        except Exception as e:
            return f"Sorry, I couldn't fetch information for {symbol}. Error: {str(e)}"

    def handle_education(self, message):
        edu_responses = {
            "buy": "Ideally when it's undervalued or after a dip, but long-term investing and consistency are more important than perfect timing.",
            "hello": "Hello, How should I help you in stock investment",
            "stock": "A stock represents ownership in a company. When you buy a stock, you own a piece of that company.",
            "dividend": "A dividend is a portion of a company’s earnings distributed to shareholders.",
            "mutual fund": "A mutual fund pools money from many investors to purchase a diversified portfolio of stocks and bonds.",
            "etf": "An ETF (Exchange-Traded Fund) is a type of investment fund traded on stock exchanges, much like stocks.",
            "portfolio": "A portfolio is a collection of financial assets such as stocks, bonds, and cash held by an investor.",
            "how to invest": "Start by setting financial goals, learn basic investment options (stocks, bonds, funds), and consider speaking with a financial advisor.",
            "investment tips": "Invest for the long term, diversify your portfolio, avoid emotional decisions, and review your strategy regularly.",
            "market": "Open a brokerage account, add money, research stocks or funds, and start with small, consistent investments.",
            "work":"The stock market is a platform where investors buy and sell shares of public companies. Prices change based on demand, supply, and market news.",
            "money":"You can earn through price appreciation (selling at a higher price) and dividends (profit sharing).",
            "long-term vs short-term investing":"Long-term investing means holding assets for years to build wealth  while short-term investing focuses on quick profits within months or even days.",
            "go up and down":"Prices change due to company performance, news, investor sentiment, economic trends, and supply-demand dynamics.",
            "difference":"Stocks are individual company shares. Mutual funds are collections of stocks or bonds managed by professionals, offering diversification."

        }

        for keyword, response in edu_responses.items():
            if keyword in message:
                return response

        return "I'm happy to help with investing! Ask about dividends, ETFs, mutual funds, or how to get started."

    def get_stock_data(self, symbol, period="1y"):
        if symbol not in self.stock_data_cache:
            self.stock_data_cache[symbol] = yf.download(symbol, period=period)
        return self.stock_data_cache[symbol]
