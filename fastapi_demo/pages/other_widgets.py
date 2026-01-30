import streamlit as st
import numpy as np
import pandas as pd

st.title("Slider")

x = st.slider('x')  # 👈 this is a widget
st.write(x, 'squared is', x * x)

st.title("Checkboxes")
is_checked = st.checkbox('Show dataframe')
if is_checked:
    chart_data = pd.DataFrame(
       np.random.randn(20, 3),
       columns=['a', 'b', 'c'])

    st.write(chart_data)

st.title("Select options")
df = pd.DataFrame({
    'first column': [1, 2, 3, 4],
    'second column': [10, 20, 30, 40]
    })

option = st.selectbox(
    'Which number do you like best?',
     [123, "SERJ", 433])

'You selected: ', option