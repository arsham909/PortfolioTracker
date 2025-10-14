import yfinance as yf
from rich import print as rprint

dat = yf.Ticker('AAPL')
# app = dat.info


tickers = yf.Tickers('MSFT AAPL GOOG')
# for i in ('MSFT AAPL GOOG'.split(' ')):
#     test = tickers.tickers[f'{i}'].info
# get = yf.download(['MSFT', 'AAPL', 'GOOG'], period='1mo')
#     rprint(test)
# y = yf.Market(market= 'us_market')
# s = dat.fast_info
# d = dat[:]
# sums = sum(d)/ len(d)
# rprint(d.to_list())
# print(sum(d.to_list())/ len(d.to_list()))
# rprint(dat.get_info())
# infos = dat.get_info()
for dat in ('MSFT AAPL GOOG'.split(' ')):
    infos = tickers.tickers[f'{dat}'].info
    for i in ['dividendYield', 'open', 'ask', 'currency']:
        rprint(infos[f'{i}'])    
# rprint(dat.get_fast_info()['currency'])