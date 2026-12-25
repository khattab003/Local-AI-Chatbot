# Local AI Chatbot

A local chatbot built with Python, Streamlit, Ollama, and Qwen3:0.6b.

## Features

- Chat interface with separate user and assistant messages.
- Sends conversation history to Ollama so follow-up questions have context.
- New Chat creates an independent conversation.
- Saved conversations appear in the sidebar.
- Conversations are stored as JSON files in `conversations/`.
- Reopen conversations after closing and restarting the app.
- Basic Ollama connection/error handling.
- Chat data remains on this computer; conversation JSON files are excluded from Git by `.gitignore`.

## Requirements

- Windows, macOS, or Linux
- Python 3.10+
- Ollama installed and running
- The `qwen3:0.6b` model

## Setup on Windows (VS Code)

Open the project folder in VS Code, then open **Terminal → New Terminal**.

### 1. Create and activate a virtual environment

```powershell
python -m venv .venv
.\.venv\Scripts\Activate.ps1
```

If PowerShell blocks activation, run this once in the same terminal:

```powershell
Set-ExecutionPolicy -Scope Process -ExecutionPolicy Bypass
.\.venv\Scripts\Activate.ps1
```

### 2. Install Python packages

```powershell
python -m pip install --upgrade pip
pip install -r requirements.txt
```

### 3. Download the required model

Make sure the Ollama desktop application is running, then run:

```powershell
ollama pull qwen3:0.6b
```

Optional model test:

```powershell
ollama run qwen3:0.6b
```

Type a question, then type `/bye` to exit the model prompt.

### 4. Start the chatbot

```powershell
streamlit run app.py
```

Streamlit should open the app in your browser. If it does not, open the local URL printed in the terminal (usually `http://localhost:8501`).

## How to test the assignment

1. Send: `Hello, introduce yourself.`
2. Ask a follow-up: `Can you explain your previous answer in simpler words?`
3. Click **New Chat** and send a different question.
4. Switch between the saved conversations in the sidebar.
5. Stop Streamlit with `Ctrl+C` in the terminal.
6. Run `streamlit run app.py` again and confirm the saved chats are still available.

## Project structure

```text
Local-AI-Chatbot/
├── app.py
├── chatbot.py
├── conversation_manager.py
├── requirements.txt
├── README.md
├── .gitignore
└── conversations/
    └── .gitkeep
```

## Notes

- Model responses are generated locally through Ollama; the first response can take longer while the model loads.
- The project uses the required model name `qwen3:0.6b`.
- Saved chat JSON files are local runtime data and should not be committed to GitHub.
- https://github.com/fahir1711/AI-Recruitment-Screening-Assistant.git

قمت بتطوير مشروع AI Recruitment Screening Assistant، وهو نظام توظيف ذكي يعتمد على الذكاء الاصطناعي لمساعدة قسم الموارد البشرية في تحليل السير الذاتية.

استخدمت Python لبناء النظام، ودمجت نموذج Qwen 2.5 من خلال Ollama حتى أتمكن من تحليل النصوص محليًا. كما أضفت إمكانية استخراج المعلومات من ملفات PDF وWord باستخدام مكتبات متخصصة.

يقوم النظام بتحليل الوصف الوظيفي واستخراج المهارات والخبرات والشهادات المطلوبة، ثم يحلل السير الذاتية ويستخرج بيانات المرشحين ومؤهلاتهم، وبعد ذلك يقارنها بمتطلبات الوظيفة ويحسب درجة المطابقة ويرتب المرشحين.

أنجزت البنية الأساسية ونجحت في اختبار تحليل الوصف الوظيفي واستخراج السيرة الذاتية،









التاست 2
https://github.com/khattab003/Local-AI-Chatbot.git

 مشروع روبوت المحادثة بالذكاء الاصطناعي المحلي (Local AI Chatbot).

هو روبوت محادثة يعمل محليًا على جهاز الكمبيوتر الخاص بي باستخدام لغة البرمجة Python، ومكتبة Streamlit، وبرنامج Ollama، ونموذج الذكاء الاصطناعي Qwen3:0.6b.

يستطيع المستخدم إرسال الرسائل واستقبال إجابات مولّدة بواسطة الذكاء الاصطناعي من خلال واجهة Streamlit.

يحتفظ روبوت المحادثة بسجل المحادثة، ويرسل الرسائل السابقة إلى نموذج الذكاء الاصطناعي حتى يتمكن من فهم الأسئلة اللاحقة ومتابعة سياق المحادثة.

كما يتيح للمستخدم إنشاء محادثات جديدة، وحفظها في ملفات بصيغة JSON، وإعادة فتح المحادثات السابقة حتى بعد إغلاق التطبيق وإعادة تشغيله.

وأخيرًا، استخدمت Git وGitHub لإدارة إصدارات المشروع ورفع ملفات الكود المصدري إلى GitHub.


