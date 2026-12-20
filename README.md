
# 🧠 FeedbackMind AI
### AI-Powered Customer Feedback Intelligence with Persistent Memory

FeedbackMind AI is an intelligent customer feedback analysis platform built using **Python, Streamlit, Groq AI, and Hindsight Persistent Memory**.

It helps businesses understand customer experiences, remember previous complaints, identify recurring problems, analyze sentiment, and generate actionable product recommendations.

---

## 🚀 Problem Statement

Traditional AI feedback systems often analyze customer feedback as isolated interactions.

They struggle to:
- Remember previous customer complaints.
- Identify recurring customer problems.
- Connect historical and current feedback.
- Understand long-term customer sentiment.
- Generate recommendations based on past experiences.

As a result, businesses may repeatedly encounter the same problems without understanding their history.

## 💡 Our Solution

FeedbackMind AI combines Groq's AI capabilities with Hindsight's persistent memory.

It stores customer feedback, retrieves relevant historical experiences, identifies recurring patterns, and generates intelligent business insights.

Unlike traditional feedback analysis systems, FeedbackMind uses persistent memory to connect customer experiences over time.

---

## ✨ Key Features

### 1. 📩 Customer Feedback Analysis
- Submit customer feedback.
- Analyze customer sentiment.
- Identify the main problem.
- Determine issue priority.
- Compare new feedback with previous memories.
- Save analyzed feedback to Hindsight.

### 2. 📊 AI-Powered Insights
- Ask questions about customer feedback.
- Identify common complaints.
- Discover recurring issues.
- Analyze customer experience patterns.
- Generate product improvement recommendations.

### 3. 🧠 Persistent Memory Timeline
- Store customer feedback using Hindsight.
- Retrieve historical customer experiences.
- Search relevant memories.
- Understand recurring customer problems over time.

### 4. 📈 Analytics Dashboard
- Display retrieved memory counts.
- Track upload-related issues.
- Identify customer references.
- Visualize recurring problems.
- Generate AI-powered sentiment analysis.
- Display product recommendations.

---

## 🛠️ Technology Stack

| Technology | Purpose |
|---|---|
| Python | Core programming language |
| Streamlit | Interactive web application |
| Groq AI | AI-powered feedback analysis |
| Hindsight | Persistent customer memory |
| Python-dotenv | Environment configuration |

---

## 🏗️ System Architecture

```text
          CUSTOMER FEEDBACK
                  |
                  v
          STREAMLIT APPLICATION
                  |
          +-------+-------+
          |               |
          v               v
       GROQ AI         HINDSIGHT
          |           PERSISTENT
          |             MEMORY
          |               |
          v               v
     AI ANALYSIS     MEMORY RETRIEVAL
          |               |
          +-------+-------+
                  |
                  v
        CUSTOMER INTELLIGENCE
                  |
          +-------+-------+
          |               |
          v               v
     AI INSIGHTS      ANALYTICS
          |               |
          +-------+-------+
                  |
                  v
       PRODUCT RECOMMENDATIONS
```

---

## 📸 Application Screenshots

Screenshots demonstrating FeedbackMind AI and its integration with Hindsight Cloud.

### 1. Application Home Page

![FeedbackMind Home](screenshots/01_homepage.png)

### 2. Customer Feedback Submission

![Feedback Submission](screenshots/02_submit_feedback.png)

### 3. AI Feedback Analysis

![AI Analysis](screenshots/03_ai_analysis.png)

### 4. AI Insights

![AI Insights](screenshots/04_ai_insights.png)

### 5. Memory Timeline

![Memory Timeline](screenshots/05_memory_timeline.png)

### 6. Analytics Dashboard

![Analytics](screenshots/06_analytics.png)

### 7. Hindsight Cloud Dashboard

![Hindsight Cloud](screenshots/07_hindsight_cloud.png)

### 8. Persistent Customer Memories

![Hindsight Memories](screenshots/08_hindsight_memories.png)

> Note: Update screenshot filenames if your actual files use different names.

---

## ⚙️ Installation and Setup

### Prerequisites

- Python 3.10 or later
- Groq API key
- Hindsight API key
- Git

### Step 1: Clone the Repository

```bash
git clone https://github.com/leelasupriya06-cmyk/FeedbackMind.git
```

### Step 2: Navigate to the Project

```bash
cd FeedbackMind
```

### Step 3: Create a Virtual Environment

```bash
python -m venv venv
```

### Step 4: Activate the Virtual Environment

Windows PowerShell:

```powershell
.\venv\Scripts\Activate.ps1
```

### Step 5: Install Dependencies

```bash
pip install -r requirements.txt
```

### Step 6: Configure Environment Variables

Create a `.env` file in the project directory.

Add:

```env
GROQ_API_KEY=your_groq_api_key

HINDSIGHT_API_KEY=your_hindsight_api_key

HINDSIGHT_BASE_URL=https://api.hindsight.ai

HINDSIGHT_BANK_ID=feedbackmind-product-feedback
```

**Important:** Never upload your actual API keys or `.env` file to GitHub.

### Step 7: Run the Application

```bash
streamlit run app.py
```

The application will open in your browser.

---

## 🎯 Example Use Case

**Customer ID:** CUST101

**Customer Feedback:**

"I am facing repeated problems while uploading large PDF files. The upload keeps failing, and sometimes the application crashes. This is affecting my work. Please fix this issue as soon as possible."

**FeedbackMind AI identifies:**
- Sentiment: Negative.
- Main issue: Large PDF upload failures.
- Priority: High.
- Recurring issue: Checked against historical memories.
- Recommended action: Investigate upload stability, optimize file processing, and improve crash monitoring.

The feedback and its AI analysis are saved in Hindsight for future retrieval.

---

## 🔮 Future Enhancements

- Advanced customer segmentation.
- Real-time feedback monitoring.
- Automated issue prioritization.
- Historical sentiment trend analysis.
- Exportable business intelligence reports.
- Advanced customer experience analytics.

---

## 🌟 Innovation

FeedbackMind AI combines generative AI with persistent memory.

Instead of treating every customer interaction independently, it remembers historical experiences and uses them to generate more context-aware insights.

This transforms customer feedback from isolated messages into continuous business intelligence.

---

## 👩‍💻 Project Information

**Project Name:** FeedbackMind AI

**Category:** Artificial Intelligence / Customer Feedback Intelligence

**Technologies:** Python, Streamlit, Groq AI, Hindsight

**GitHub Repository:**

https://github.com/leelasupriya06-cmyk/FeedbackMind

---

### Built with ❤️ using Groq AI and Hindsight Persistent Memory.

**FeedbackMind AI — Remember Every Feedback. Improve Every Experience.**
