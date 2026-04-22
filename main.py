import streamlit as st
import yfinance as yf
import pandas_ta as ta
import plotly.graph_objects as go

# 앱 제목
st.title("이안님의 단기매매 분석 도구")

# 종목 입력창 (사이드바)
ticker = st.sidebar.text_input("종목코드 입력 (예: 삼성전자 005930.KS)", "005930.KS")
period = st.sidebar.selectbox("데이터 기간", ["3mo", "6mo", "1y"])

# 데이터 불러오기
data = yf.download(ticker, period=period)

if not data.empty:
    # 기술적 지표 계산 (5일, 20일 이평선 및 RSI)
    data['SMA5'] = ta.sma(data['Close'], length=5)
    data['SMA20'] = ta.sma(data['Close'], length=20)
    data['RSI'] = ta.rsi(data['Close'], length=14)

    # 차트 그리기
    fig = go.Figure()
    fig.add_trace(go.Candlestick(x=data.index, open=data['Open'], high=data['High'], 
                                 low=data['Low'], close=data['Close'], name='주가'))
    fig.add_trace(go.Scatter(x=data.index, y=data['SMA5'], name='5일선', line=dict(color='orange')))
    fig.add_trace(go.Scatter(x=data.index, y=data['SMA20'], name='20일선', line=dict(color='blue')))
    
    st.plotly_chart(fig)

    # RSI 지표 요약 및 단기매매 조언
    current_rsi = data['RSI'].iloc[-1]
    st.subheader(f"RSI 지표 (현재: {current_rsi:.2f})")
    st.line_chart(data['RSI'])
    
    if current_rsi <= 30:
        st.success("💡 현재 과매도 구간입니다. 분할 매수를 검토해보세요!")
    elif current_rsi >= 70:
        st.warning("⚠️ 현재 과열 구간입니다. 분할 매도를 검토해보세요!")
    else:
        st.info("현재는 안정적인 흐름을 보이고 있습니다.")
else:
    st.error("종목 코드를 확인해주세요. (한국 주식은 코스피 .KS / 코스닥 .KQ)
