import streamlit as st
from datetime import datetime

# 页面设置
st.set_page_config(page_title="AI课程作业", page_icon="🤖")

# ======================
# 在这里改你的学号和姓名
# ======================
st.title("🤖 简易AI问答助手")
st.subheader("学号：在这里写你的学号")
st.subheader("姓名：在这里写你的姓名")
st.divider()

st.write("你可以问我简单问题，我会进行回答～")

question = st.text_input("请输入问题：")

if question:
    q = question.lower()

    if "你好" in q or "hello" in q:
        st.success("你好呀！我是课程作业AI助手 😊")
    elif "时间" in q or "几点" in q:
        now = datetime.now().strftime("%Y-%m-%d %H:%M:%S")
        st.success(f"当前时间：{now}")
    elif "名字" in q or "谁" in q:
        st.success("我是简易AI问答助手，为课程作业开发！")
    elif "谢谢" in q:
        st.success("不客气！")
    else:
        st.success("收到你的问题，我正在学习中～")