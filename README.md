
@'
# 🧠 FeedbackMind AI

### AI-Powered Customer Feedback Intelligence with Persistent Memory

FeedbackMind is an intelligent customer feedback analysis application combining Groq AI and Hindsight persistent memory to understand customer experiences, identify recurring problems, and generate actionable product recommendations.

## 🚀 Problem Statement

Traditional AI feedback systems often analyze customer feedback as isolated interactions. They struggle to remember previous complaints and identify recurring customer problems over time.

## 💡 Our Solution

FeedbackMind combines AI-powered analysis with persistent memory.

It remembers previous customer feedback, retrieves relevant historical experiences, identifies recurring issues, and generates intelligent business insights.

## ✨ Key Features

- Customer feedback submission and analysis.
- Groq-powered AI sentiment classification.
- Persistent memory using Hindsight.
- Historical customer feedback retrieval.
- Recurring issue identification.
- AI-generated product recommendations.
- Interactive analytics dashboard.
- Customer memory timeline.
- AI-powered product insights.

## 🛠️ Technology Stack

| Technology | Purpose |
|---|---|
| Python | Core programming |
| Streamlit | User interface |
| Groq | AI analysis |
| Hindsight | Persistent memory |
| Python-dotenv | Environment configuration |

## 🏗️ Architecture

Customer Feedback
       |
       v
Streamlit Application
       |
       +------------------+
       |                  |
       v                  v
     Groq AI           Hindsight
       |                  |
       +--------+---------+
                |
                v
       Customer Intelligence
                |
                v
       Analytics Dashboard
                |
                v
       Product Recommendations

## 📋 Application Modules

### 1. Submit Feedback
Accepts customer feedback, retrieves relevant historical memories and generates AI analysis.

### 2. AI Insights
Identifies recurring themes and answers questions about historical customer feedback.

### 3. Memory Timeline
Retrieves and displays relevant memories stored in Hindsight.

### 4. Analytics Dashboard
Displays:
- Retrieved memories.
- Upload issue mentions.
- Customer references.
- Recurring issues.
- AI-generated sentiment indicators.
- Dynamic product recommendations.

## ⚙️ Installation

Clone the repository:

```bash
git clone https://github.com/leelasupriya06-cmyk/FeedbackMind.git
```

Navigate into the project:

```bash
cd FeedbackMind
```

Create a virtual environment:

```bash
python -m venv venv
```

Activate it:

```powershell
venv\Scripts\activate
```

Install dependencies:

```bash
pip install -r requirements.txt
```

## 🔐 Environment Variables

Create a `.env` file:

```env
GROQ_API_KEY=your_groq_api_key
HINDSIGHT_API_KEY=your_hindsight_api_key
HINDSIGHT_BASE_URL=https://api.hindsight.ai
HINDSIGHT_BANK_ID=feedbackmind-product-feedback
```

Never upload actual API keys to GitHub.

## ▶️ Run the Application

```bash
streamlit run app.py
```

## 🔮 Future Enhancements

- Advanced customer segmentation.
- Real-time feedback monitoring.
- Automated issue prioritization.
- Historical trend analysis.
- Exportable business intelligence reports.

## 👩‍💻 Project

**FeedbackMind AI**

Built using Python, Streamlit, Groq and Hindsight.
'@ | Set-Content README.md -Encoding utf8
