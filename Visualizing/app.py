from flask import Flask, request, render_template, url_for
import pandas as pd 
# __name__ : 현재 파일의 이름
app = Flask(__name__)

# ===========================
# 웹서버를 사용할 주소들의 목록

# base_url -> 127.0.0.1:5000
# base_url + '/' 주소로 요청이 들어왔을때
# 바로 아래의 함수를 호출
# 함수를 생성할때 유의할 점은 함수의 이름은 중복 불가
@app.route('/')
def index():
    # 현재 작업 경로에서 하위 디렉토리인 
    # templates 안에 있는 index.html를 되돌려준다.
    # sample dataframe load
    # 현재경로에서 static 폴더, data 폴더로 이동해서 AAPL.csv 파일 찾는다
    df = pd.read_csv('static/data/AAPL.csv')
    # 하위 데이터 30개만 필터
    df = df.tail(30)
    # index.html에서 table 에 컬럼의 이름들을 사용하기 위해 list gudxodml columns 를 생성
    cols = list(df.columns)
    #table에 데이터의 값들을 [{},{},{}] 형태로 생성
    # cols와 values를 이용하여 index.html에서 table 태그를 생성
    # chart에 사용할 x축의 데이터와 y축의 데이터를 list형태로 생성
    values = df.to_dict(orient='records')
    x = df['Data'].to_list()
    y = df['Volume'].to_list
    # cols와 values를 이용하여 index.html 에서 table 태그를 생성
    return render_template('index.html',
                           cols = cols,
                           values = values,
                           x=x, y=y)


@app.route('/second')
def second():
    df = pd.read_csv('/Users/isumi/Desktop/Data_Analyst_Bootcamp/Visualizing/static/data/AAPL.csv')
    
    return render_template('index2.html')

@app.route('/third')
def third():
    df = pd.read_csv('static/data/AAPL.csv')
    df = df.tail(30)
    cols = list(df.columns)
    values = df.to_dict(orient='records')
    x = df['Data'].to_list()
    y = df['Low'].to_list()
    y2 = df['High'].to_list()
    return render_template('index3.html')







# ===========================

# 웹 서버를 실행 
# debug= True는 파일이 저장될때 마다 웹서버를 자동으로 재시작
app.run(debug=True)