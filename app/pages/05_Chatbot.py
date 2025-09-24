import streamlit as st
import os
import sys
from pathlib import Path

# Add paths for imports
sys.path.append('.')
sys.path.append('src')
sys.path.append('app')

try:
    from app.rag.retriever import Retriever
    from app.rag.prompts import SYSTEM_PROMPT, USER_PROMPT_TEMPLATE
except ImportError:
    from rag.retriever import Retriever
    from rag.prompts import SYSTEM_PROMPT, USER_PROMPT_TEMPLATE

from dotenv import load_dotenv

load_dotenv()

st.header("🤖 Chatbot (RAG)")

# Kiểm tra index files
index_path = Path("app/rag/index.faiss")
meta_path = Path("app/rag/meta.json")

if not (index_path.exists() and meta_path.exists()):
    st.warning("Chưa có index. Hãy chạy: `make build-index`")
    st.info("""
    **Hướng dẫn:**
    1. Đảm bảo có tài liệu trong `app/rag/kb/`
    2. Chạy `make build-index` để tạo FAISS index
    3. Refresh trang này
    """)
    st.stop()

# Khởi tạo retriever
if "retriever" not in st.session_state:
    try:
        st.session_state.retriever = Retriever()
        st.success("✅ Đã load RAG index thành công!")
    except Exception as e:
        st.error(f"Lỗi load index: {e}")
        st.stop()

# Chat interface
st.subheader("Đặt câu hỏi về phương pháp, số liệu, thuật ngữ...")

# Input
question = st.text_input("Câu hỏi của bạn:", placeholder="Ví dụ: Sharpe ratio là gì? Cách tính CAGR?")

if question:
    with st.spinner("Đang tìm kiếm..."):
        try:
            # Retrieve relevant chunks
            hits = st.session_state.retriever.retrieve(question, k=4)
            
            # Display results
            st.subheader("📚 Nguồn trích dẫn")
            
            for hit in hits:
                with st.expander(f"[{hit['rank']}] {hit['source']} (Score: {hit['score']:.3f})"):
                    st.write(hit['preview'])
            
            # Simple answer (extractive)
            st.subheader("💡 Câu trả lời")
            if hits:
                context = "\n\n".join([f"**{h['source']}:** {h['preview']}" for h in hits])
                st.write("**Dựa trên tài liệu:**")
                st.write(context)
                
                # Optional: OpenAI integration
                if os.getenv("OPENAI_API_KEY"):
                    st.info("🔮 Có OpenAI API key - có thể tích hợp để sinh câu trả lời tự nhiên hơn")
                else:
                    st.info("💡 Để có câu trả lời tự nhiên hơn, hãy set OPENAI_API_KEY trong file .env")
            else:
                st.warning("Không tìm thấy thông tin liên quan trong tài liệu.")
                
        except Exception as e:
            st.error(f"Lỗi: {e}")

# Sidebar info
st.sidebar.markdown("### 📖 Tài liệu có sẵn")
st.sidebar.markdown("""
- **Methodology.md**: Phương pháp luận backtest
- **Glossary_finance.md**: Thuật ngữ tài chính
""")

st.sidebar.markdown("### 💡 Gợi ý câu hỏi")
st.sidebar.markdown("""
- "Sharpe ratio là gì?"
- "Cách tính CAGR?"
- "Mean reversion hoạt động như thế nào?"
- "Drawdown là gì?"
- "SMA crossover strategy"
""")
