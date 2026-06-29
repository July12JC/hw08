import numpy as np
import os
import faiss
import torch
from transformers import AutoTokenizer, AutoModel
import requests
from dotenv import load_dotenv

# 加载环境变量
load_dotenv()
API_KEY = os.getenv("LLM_API_KEY")
LLM_ENDPOINT = os.getenv("LLM_ENDPOINT")

# 加载中文嵌入模型
tokenizer = AutoTokenizer.from_pretrained("BAAI/bge-small-zh")
embed_model = AutoModel.from_pretrained("BAAI/bge-small-zh")
embed_model.eval()

# 全局FAISS索引、文本块存储
index = None
text_chunks = []

def get_embedding(text: str):
    """文本转为语义向量"""
    inputs = tokenizer(text, return_tensors="pt", padding=True, truncation=True)
    with torch.no_grad():
        model_output = embed_model(**inputs)
        # 取cls向量
        vec = model_output.last_hidden_state[:, 0, :]
    return vec.numpy()

def build_vector_store(chunks):
    """构建FAISS向量库"""
    global index, text_chunks
    text_chunks = chunks
    dim = get_embedding("test").shape[1]
    index = faiss.IndexFlatL2(dim)
    all_vecs = []
    for chunk in chunks:
        vec = get_embedding(chunk)
        all_vecs.append(vec)
    all_vecs = np.vstack(all_vecs)
    index.add(all_vecs)


def rag_answer(user_q: str, top_k=3):
    # 检索流程保留
    q_vec = get_embedding(user_q)
    dists, idxes = index.search(q_vec, top_k)
    ctx_list = [text_chunks[i] for i in idxes[0] if i < len(text_chunks)]
    ctx_text = "\n\n".join(ctx_list)
    # 不调用LLM，只输出检索文本提示
    ans = "LLM接口返回异常无法解析，仅展示检索参考原文：\n\n" + ctx_text
    return ans, ctx_text