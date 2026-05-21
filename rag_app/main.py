from fastapi import FastAPI
from fastapi.responses import HTMLResponse

from .knowledge import load_knowledge
from .rag import RagChain
from .retriever import Retriever
from .schemas import ChatRequest


app = FastAPI(title="FastAPI RAG Demo")

KNOWLEDGE = load_knowledge()
RETRIEVER = Retriever(KNOWLEDGE)
RAG_CHAIN = RagChain(RETRIEVER)


@app.get("/", response_class=HTMLResponse)
def home():
    return """
    <!doctype html>
    <html lang="zh-CN">
    <head>
      <meta charset="utf-8">
      <title>FastAPI RAG Demo</title>
      <style>
        body { font-family: Segoe UI, Microsoft YaHei UI, sans-serif; margin: 24px; background:#f6f8fb; color:#1f2937; }
        .wrap { max-width: 1100px; margin: 0 auto; }
        .row { display:grid; grid-template-columns: 1.1fr 0.9fr; gap: 16px; margin-top: 18px; }
        .card { background:#fff; border:1px solid #dde4ee; border-radius:12px; padding:16px; }
        textarea { width:100%; min-height:110px; padding:12px; border:1px solid #cfd8e3; border-radius:10px; resize:vertical; }
        button { margin-top: 12px; padding: 10px 16px; border:0; background:#2f5d8a; color:#fff; border-radius:8px; cursor:pointer; }
        pre { white-space: pre-wrap; margin:0; }
        .hint { color:#667085; font-size: 14px; }
        .item { padding:10px 0; border-bottom:1px solid #eef2f7; }
        .item:last-child { border-bottom:0; }
        .title { font-weight:600; }
        .meta { color:#667085; font-size:12px; margin-top:4px; }
      </style>
    </head>
    <body>
      <div class="wrap">
        <h1>FastAPI + 向量检索 + DeepSeek Demo</h1>
        <p class="hint">这是一个完整链路的 RAG 教学版：知识库 -> embedding / 向量检索 -> 大模型生成。</p>
        <textarea id="question" placeholder="例如：SQL代码里为什么不能写 select *？"></textarea>
        <button onclick="ask()">提问</button>
        <div class="row">
          <div class="card">
            <h3>命中知识</h3>
            <div id="matches"></div>
          </div>
          <div class="card">
            <h3>回答结果</h3>
            <pre id="answer">等待提问...</pre>
          </div>
        </div>
      </div>
      <script>
        async function ask() {
          const question = document.getElementById("question").value.trim();
          if (!question) return;
          document.getElementById("answer").textContent = "处理中...";
          document.getElementById("matches").innerHTML = "";
          const res = await fetch("/api/chat", {
            method: "POST",
            headers: { "Content-Type": "application/json" },
            body: JSON.stringify({ question })
          });
          const data = await res.json();
          document.getElementById("answer").textContent = data.answer;
          document.getElementById("matches").innerHTML = (data.matches || []).map(item =>
            `<div class="item"><div class="title">${item.title}</div><div class="meta">${item.category} · score ${item.score}</div><div>${item.content}</div></div>`
          ).join("") || "<div class='hint'>未命中相关知识</div>";
        }
      </script>
    </body>
    </html>
    """


@app.get("/api/health")
def health():
    return {
        "ok": True,
        "knowledge_count": len(KNOWLEDGE),
    }


@app.post("/api/chat")
async def chat(payload: ChatRequest):
    return await RAG_CHAIN.run(payload.question)
