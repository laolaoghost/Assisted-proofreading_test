import streamlit as st
import pandas as pd
from docx import Document
import difflib

st.set_page_config(page_title="Excel vs Word 核对系统", layout="wide")

st.title("📊 Excel 排产单 vs Word 标准核对系统")

col1, col2 = st.columns(2)

# ---- 左侧：Excel ----
with col1:
    st.header("📂 上传排产单 (Excel)")
    excel_file = st.file_uploader("上传每日排产单", type=["xlsx"])
    df = None
    if excel_file:
        df = pd.read_excel(excel_file)
        st.dataframe(df, height=400, use_container_width=True)
    search_code = st.text_input("🔍 输入物料代码以核对")

# ---- 右侧：Word ----
with col2:
    st.header("📘 上传标准文件 (Word)")
    word_file = st.file_uploader("上传标准文件", type=["docx"])
    result_area = st.empty()

    if word_file and search_code:
        doc = Document(word_file)
        texts = [p.text for p in doc.paragraphs if p.text.strip()]
        matches = [t for t in texts if search_code in t]
        
        # 模糊匹配
        if not matches:
            closest = difflib.get_close_matches(search_code, texts, n=3, cutoff=0.5)
            if closest:
                st.info("🔍 未完全匹配，显示相似内容：")
                for c in closest:
                    st.write(f"- {c}")
            else:
                st.error("❌ 未找到匹配标准，请人工核对。")
        else:
            st.success(f"✅ 找到 {len(matches)} 条匹配：")
            for m in matches:
                st.write(m)

