# 🎓 College Curriculum RAG Chatbot (Groq + LangChain + FAISS)

An AI-powered chatbot that allows students and teachers to query **course syllabus and curriculum documents** using natural language.

This chatbot uses **Retrieval-Augmented Generation (RAG)** to provide accurate answers strictly from academic PDFs such as:

- BBA Syllabus
- BBA Model Curriculum
- BCA Syllabus
- BCA Model Curriculum

---

# 🚀 Features

- 🎯 Course-based filtering (BBA / BCA)
- ⚡ Fast responses using Groq LLM (Llama3)
- 📄 Answers grounded in syllabus PDFs
- 🧠 Semantic search using FAISS + embeddings
- 🌐 Simple web interface using Flask
- 🔍 Context-aware answers (no hallucination)

---

# 🧠 How It Works (RAG Pipeline)


User Question
↓
Course Selection (BBA / BCA)
↓
Load Course-Specific Vector DB
↓
Retriever (FAISS)
↓
Relevant Document Chunks
↓
Groq LLM (Llama3)
↓
Final Answer


---

# 📂 Project Structure


college_curriculum_chatbot/
│
├── app.py
├── requirements.txt
├── .env
├── README.md
├── .gitignore
│
├── data/
│ ├── raw/
│ │ ├── bba_syllabus.pdf
│ │ ├── bba_model_curriculum.pdf
│ │ ├── bca_syllabus.pdf
│ │ └── bca_model_curriculum.pdf
│ │
│ ├── processed/
│ │ └── cleaned_documents.txt
│ │
│ ├── vector_store_bba/
│ └── vector_store_bca/
│
├── scripts/
│ ├── clean_and_prepare.py
│ ├── build_bba_index.py
│ ├── build_bca_index.py
│ │
│ └── logic/
│ └── rag_chain.py
│
├── templates/
│ └── index.html
│
└── static/
├── script.js
└── style.css


---

# ⚙️ Setup Instructions

## 1️⃣ Clone the Repository


git clone https://github.com/your-username/college-curriculum-chatbot.git

cd college-curriculum-chatbot


---

## 2️⃣ Create Virtual Environment


python -m venv .venv
.venv\Scripts\activate


---

## 3️⃣ Install Dependencies


pip install -r requirements.txt


---

## 4️⃣ Add Groq API Key

Create a `.env` file:


GROQ_API_KEY=your_api_key_here


---

# 📄 Data Preparation

## Step 1: Add PDFs

Place all syllabus files inside:


data/raw/


---

## Step 2: Clean PDFs


python scripts/clean_and_prepare.py


---

## Step 3: Build Vector Databases


python scripts/build_bba_index.py
python scripts/build_bca_index.py


---

# ▶️ Run the Application


python app.py


Open in browser:


http://127.0.0.1:5000


---

# 💬 Example Queries

### For Students

- What subjects are in BCA semester 3?
- Explain Data Structures syllabus
- What topics are covered in Operating Systems?

### For Teachers

- Show model curriculum for BBA
- What modules are included in DBMS?
- How many credits are assigned to Python?

---

# 🧩 Tech Stack

| Component | Technology |
|----------|-----------|
| LLM | Groq (Llama3) |
| Framework | LangChain |
| Vector DB | FAISS |
| Embeddings | HuggingFace |
| Backend | Flask |
| Frontend | HTML + JS |
| PDF Parsing | PyPDF |

---

# 🔥 Key Design Decision

Instead of combining all data, the system uses:


Separate Vector Databases per Course


This improves:

- Accuracy
- Speed
- Context relevance

---

# 📈 Future Improvements

- 📚 Semester-based filtering
- 📄 Source citation (PDF page number)
- 🔍 Hybrid search (BM25 + vector)
- 💬 Chat history (memory)
- 🎨 ChatGPT-style UI
- 🚀 Deployment (Render / AWS)

---

# 📊 Project Impact (PAR Method)

### Problem
Students struggle to quickly access syllabus details across multiple documents.

### Action
Built a RAG-based chatbot using FAISS and Groq LLM with course-based filtering.

### Result
- ⚡ Sub-second response time
- 🎯 High accuracy due to filtered retrieval
- 📚 Simplified access to academic content

---

# 📜 License

This project is open-source and available under the MIT License.

---

# 🙌 Acknowledgements

- LangChain
- Groq API
- HuggingFace
- FAISS