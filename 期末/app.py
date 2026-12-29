import streamlit as st

st.set_page_config(
    page_title="华文小助手",
    page_icon="📚",
    layout="wide"
)

st.title("华文小助手 · 国际中文备课 Agent")
st.write("面向国际中文教师的备课辅助工具。")

lesson_name = st.text_input(
    "请输入课文名称",
    placeholder="例如：我的学校"
)

if st.button("生成备课方案"):
    if not lesson_name.strip():
        st.warning("请先输入课文名称。")
    else:
        st.success(f"已收到课文：{lesson_name}")
        st.write("当前版本已完成 Streamlit 页面入口和基础交互。")