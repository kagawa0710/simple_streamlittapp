import streamlit as st
import pandas as pd
import numpy as np

st.title('GUIデモ')

st.write("PythonだけでWebアプリが作れます。")

# データの作成
df = pd.DataFrame(
    np.random.randn(20, 3),
    columns=['a', 'b', 'c'])

# グラフの描画も1行
st.line_chart(df)

# インタラクティブなウィジェット
if st.button('ここを押してみて'):
    st.balloons()  # 風船が飛びます