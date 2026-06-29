基于检索增强生成（RAG）实现文档解析、语义向量检索、大模型问答的轻量化应用，支持PDF文档上传导入，精准定位文档内容并生成贴合原文的回答，避免大模型幻觉问题。
 
技术栈
 
- 开发语言：Python 3.10

- 核心依赖： torch 、 transformers 、 faiss-cpu 、 pdfplumber 、 python-dotenv 、 requests 、 streamlit 

- 嵌入模型：BAAI/bge-small-zh 中文语义嵌入模型

- 部署方式：本地虚拟环境 + Streamlit Web交互
 
环境准备
 
1. 克隆/拉取项目代码，进入项目根目录

2. 创建并激活虚拟环境
 python -m venv venv
.\venv\Scripts\Activate.ps1

3. 安装全部依赖
 pip install -r requirements.txt

4. 配置环境变量：新建  .env  文件，填入大模型接口信息
 LLM_API_KEY=你的API密钥
LLM_ENDPOINT=大模型接口地址
 
启动运行
 
1. 激活虚拟环境后执行启动命令
 streamlit run app.py

2. 浏览器自动打开本地Web页面（默认  http://localhost:8501 ）

3. 上传PDF文档完成解析入库，输入问题即可检索文档片段并生成回答
 
项目文件说明
 
表格
   
文件 作用 
rag_core.py 核心逻辑：文本向量化、FAISS向量库构建、检索、请求LLM生成回答 
app.py Streamlit 前端交互页面，上传/问答展示 
requirements.txt 项目依赖清单 
.env 密钥&接口配置（需自行创建，不上传仓库） 
report.md 项目开发总结&测试报告 
 
功能特性
 
- PDF文本自动提取、分块预处理

- BGE中文模型生成高质量语义向量

- FAISS高效相似度检索召回相关上下文

- 流式问答输出，展示检索引用片段，可溯源核对内容

- 轻量化部署，本地电脑即可运行
 
常见问题
 
1. 导入库出现波浪线：VS Code 切换解释器至项目  venv  下Python，重启Pylance语言服务

2. 启动报错模块缺失：确认虚拟环境激活，重新执行  pip install -r requirements.txt 

3. 大模型无回复：检查  .env  密钥/接口地址填写正确，网络可访问接口