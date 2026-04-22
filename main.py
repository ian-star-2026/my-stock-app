import streamlit as st
import yfinance as yf
import pandas_ta as ta
import plotly.graph_objects as go

st.title("이안님의 단기매매 분석 도구")

ticker = st.sidebar.text_input("종목코드 입력 (예: 삼성전자 005930.KS)", "005930.KS")
period = st.sidebar.selectbox("데이터 기간", ["3mo", "6mo", "1y"])

data = yf.download(ticker, period=period)

if not data.empty:
    data['SMA5'] = ta.sma(data['Close'], length=5)
    data['SMA20'] = ta.sma(data['Close'], length=20)
    data['RSI'] = ta.rsi(data['Close'], length=14)

    fig = go.Figure()
    fig.add_trace(go.Candlestick(x=data.index, open=data['Open'], high=data['High'], 
                                 low=data['Low'], close=data['Close'], name='주가'))
    fig.add_trace(go.Scatter(x=data.index, y=data['SMA5'], name='5일선', line=dict(color='orange')))
    fig.add_trace(go.Scatter(x=data.index, y=data['SMA20'], name='20일선', line=dict(color='blue')))
    
    st.plotly_chart(fig)

    st.subheader("RSI 지표 (현재: {:.2f})".format(data['RSI'].iloc[-1]))
    st.line_chart(data['RSI'])
    st.write("※ 30 이하: 과매도(매수 검토) / 70 이상: 과열(매도 검토)")
else:
    st.error
