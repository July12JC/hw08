import streamlit as st
from rag_core import build_vector_store, rag_answer

st.set_page_config(page_title="课程RAG问答助手")
st.title("课程文档RAG智能问答助手")

# 文件上传组件
upload_file = st.file_uploader("上传课程PDF文档", type="pdf")
if upload_file is not None:
    # 临时保存文件加载
    with open("temp_upload.pdf", "wb") as f:
        f.write(upload_file.getbuffer())
    try:
        build_vector_store("temp_upload.pdf")
        st.success("✅ 文档加载完成，已录入知识库，可以提问！")
    except Exception as e:
        st.error(f"文档加载失败：{str(e)}")

# 提问输入
user_q = st.text_input("输入你的课程知识点/作业相关问题：")
if user_q:
    with st.spinner("正在检索文档并生成回答..."):
        ans_text, ctx_text = rag_answer(user_q)
        st.markdown("### 回答")
        st.write(ans_text)
        st.markdown("### 检索参考原文片段")
        st.text_area("上下文", ctx_text, height=200)