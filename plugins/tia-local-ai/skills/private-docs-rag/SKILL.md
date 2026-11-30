---
name: private-docs-rag
description: Let a local model answer questions from the user's own files (PDFs, Word, notes, websites) privately, using AnythingLLM workspaces or Open WebUI knowledge bases, with good chunking, embeddings and citations. Use when the user wants to chat with documents, build a private knowledge base, an internal company assistant, or asks why the AI ignores or misreads their files.
---

# Private Docs RAG

RAG (retrieval-augmented generation) means: split documents into chunks, turn chunks into vectors with an embedding model, find the chunks closest to each question, and give only those to the chat model.

## Step 1: Pick the tool

- **AnythingLLM:** create a Workspace, upload files (PDF, TXT, DOCX and more), click to embed them, then chat. Answers show source citations. Default vector database is the built-in LanceDB; default embedder runs inside the app.
- **Open WebUI:** create a Knowledge base in the Workspace area, upload files, then attach it to a chat with `#` or to a custom model.

## Step 2: Prepare the documents

- Use text-based PDFs; scanned images need OCR first.
- One topic per file works better than one giant file.
- Remove repeated headers, footers and boilerplate.
- Keep a short "source of truth" file for prices, policies and names that change.

## Step 3: Settings that matter

| Setting | Start with | Why |
|---|---|---|
| Embedding model | The tool's default, or an Ollama embedding model | Must be the same for indexing and searching; changing it means re-embedding |
| Chunk size | 500–1,000 tokens with 10–20% overlap | Too small loses context, too big dilutes the match |
| Top results (top-k) | 4–6 chunks | More chunks need a bigger context window |
| Chat model context | Enough for the chunks plus the answer | Check memory with `model_fit.py` |
| Temperature | Low (0.1–0.3) | Fewer made-up answers |

## Step 4: A system prompt that keeps answers honest

"Answer only from the provided documents. Quote the document name for each fact. If the documents don't contain the answer, say you don't know."

## Step 5: Test

Ask 5 questions whose answers you know, including one that is not in the files. Fix by checking: was the right chunk retrieved? If not, change chunking or the embedder. If yes but the answer is wrong, use a stronger chat model or a lower temperature.

## Deliver

The tool and workspace setup, file preparation tips for their documents, the settings table filled in, the system prompt, and the 5-question test.
