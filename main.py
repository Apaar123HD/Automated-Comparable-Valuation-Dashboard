import yfinance as yf

class fetch_data:
    def __init__(self, tickers, time_period):
        self.tickers = tickers
        self.time_period = time_period
    
    def fetch_all_data(self):
        data = yf.download(tickers=self.tickers, period=self.time_period)
        return data.dropna()
    
    def fetch_info(self):
        info_dict = {}
        for ticker in self.tickers:
            stock = yf.Ticker(ticker)
            info = stock.info
            info_dict[ticker] = info
        return info_dict

class Valuations:
    def __init__(self, tickers, time_period):
        self.tickers = tickers
        self.time_period = time_period
        self.data = fetch_data(tickers, time_period).fetch_all_data()
        self.info = fetch_data(tickers, time_period).fetch_info()
    
    def PE_ratios(self):
        pe_ratios = {}
        for ticker in self.tickers:
            try:
                pe_ratios[ticker] = self.info[ticker]['trailingPE']
            except KeyError:
                pe_ratios[ticker] = None
        return pe_ratios
    
    def PB_ratios(self):
        pb_ratios = {}
        for ticker in self.tickers:
            try:
                pb_ratios[ticker] = self.info[ticker]['priceToBook']
            except KeyError:
                pb_ratios[ticker] = None
        return pb_ratios
    
    def EV_EBITDA_ratios(self):
        ev_ebitda_ratios = {}
        for ticker in self.tickers:
            try:
                ev_ebitda_ratios[ticker] = self.info[ticker]['enterpriseToEbitda']
            except KeyError:
                ev_ebitda_ratios[ticker] = None
        return ev_ebitda_ratios
    
    def EV_Sales_ratios(self):
        ev_sales_ratios = {}
        for ticker in self.tickers:
            try:
                ev_sales_ratios[ticker] = self.info[ticker]['enterpriseToRevenue']
            except KeyError:
                ev_sales_ratios[ticker] = None
        return ev_sales_ratios
    
    def ROE_ratios(self):
        roe_ratios = {}
        for ticker in self.tickers:
            try:
                roe_ratios[ticker] = self.info[ticker]['returnOnEquity']
            except KeyError:
                roe_ratios[ticker] = None
        return roe_ratios
    
    def ROA_ratios(self):
        roa_ratios = {}
        for ticker in self.tickers:
            try:
                roa_ratios[ticker] = self.info[ticker]['returnOnAssets']
            except KeyError:
                roa_ratios[ticker] = None
        return roa_ratios
    
    def EBITDA_margins(self):
        ebitda_margins = {}
        for ticker in self.tickers:
            try:
                ebitda_margins[ticker] = self.info[ticker]['ebitdaMargins']
            except KeyError:
                ebitda_margins[ticker] = None
        return ebitda_margins
    
    def net_profit_margins(self):
        net_profit_margins = {}
        for ticker in self.tickers:
            try:
                net_profit_margins[ticker] = self.info[ticker]['profitMargins']
            except KeyError:
                net_profit_margins[ticker] = None
        return net_profit_margins

if __name__ == "__main__":
    tickers = ["AAPL", "MSFT", "GOOGL"]
    time_period = "1y"
    valuation = Valuations(tickers, time_period)
    
    print("P/E Ratios:", valuation.PE_ratios())
    print("P/B Ratios:", valuation.PB_ratios())
    print("EV/EBITDA Ratios:", valuation.EV_EBITDA_ratios())
    print("EV/Sales Ratios:", valuation.EV_Sales_ratios())
    print("ROE Ratios:", valuation.ROE_ratios())
    print("ROA Ratios:", valuation.ROA_ratios())
    print("EBITDA Margins:", valuation.EBITDA_margins())
    print("Net Profit Margins:", valuation.net_profit_margins())

        


    



