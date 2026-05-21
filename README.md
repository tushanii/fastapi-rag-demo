# FastAPI RAG Demo

一个完整链路的 RAG 学习项目：

**FastAPI + sentence-transformers embedding + FAISS 向量库 + LangChain 编排 + DeepSeek**

## 项目做了什么

用户提问后，系统会按这个顺序工作：

1. 从本地知识库读取规范内容
2. 用 `sentence-transformers` 把知识转成向量
3. 用 `FAISS` 保存向量并做相似度检索
4. 用 `LangChain Runnable` 把检索和生成串起来
5. 把命中的知识和问题一起交给 DeepSeek
6. 返回答案和命中的知识条目

## 项目结构

```text
fastapi-rag-demo
├─ rag_app/
│  ├─ main.py          # FastAPI 接口入口
│  ├─ chain.py         # LangChain 风格编排层
│  ├─ rag.py           # 编排层导出
│  ├─ retriever.py     # 检索器
│  ├─ vectorstore.py   # FAISS 向量库
│  ├─ embeddings.py    # HuggingFaceEmbeddings 封装
│  ├─ llm.py           # DeepSeek 调用
│  ├─ prompts.py       # Prompt 模板
│  ├─ knowledge.py     # 读取知识库
│  ├─ schemas.py       # 请求/响应结构
│  └─ config.py        # 配置项
├─ data/knowledge.json
├─ requirements.txt
├─ requirements-rag-full.txt
├─ .env.example
├─ .gitignore
├─ render.yaml
├─ runtime.txt
└─ app.py
```

## 本地运行

进入项目目录：

```powershell
cd D:\AI咸鱼想法\fastapi-rag-demo
```

如果已经创建了 Python 3.10 虚拟环境：

```powershell
.\.venv310\Scripts\python.exe -m uvicorn rag_app.main:app --reload --port 8001
```

打开：

<http://127.0.0.1:8001>

## 环境变量

参考 `.env.example`：

- `DEEPSEEK_API_KEY`
- `DEEPSEEK_BASE_URL`
- `DEEPSEEK_MODEL`
- `EMBEDDING_MODEL_NAME`

## Render 部署

项目已包含 `render.yaml`。

在 Render 上创建 Web Service 后，配置以下环境变量：

- `DEEPSEEK_API_KEY`
- `DEEPSEEK_BASE_URL`
- `DEEPSEEK_MODEL`
- `EMBEDDING_MODEL_NAME`

默认构建命令：

```text
pip install -r requirements.txt && pip install -r requirements-rag-full.txt
```

默认启动命令：

```text
uvicorn app:app --host 0.0.0.0 --port $PORT
```

## 学习顺序

建议按这个顺序读代码：

1. `rag_app/main.py`
2. `rag_app/chain.py`
3. `rag_app/retriever.py`
4. `rag_app/vectorstore.py`
5. `rag_app/embeddings.py`
6. `rag_app/llm.py`

## 核心一句话

**先把知识变成向量存起来，提问时先检索最相关知识，再把知识交给模型生成答案。**
