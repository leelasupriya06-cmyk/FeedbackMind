
import os
import json
import asyncio
import traceback
import hashlib
import streamlit as st

from concurrent.futures import ThreadPoolExecutor
from dotenv import load_dotenv
from groq import Groq
from hindsight_client import Hindsight

# ================= CONFIGURATION =================

load_dotenv()

st.set_page_config(
    page_title="FeedbackMind AI",
    page_icon="🧠",
    layout="wide"
)


def get_config(key, default=None):
    """Read Streamlit Secrets first, then local .env."""

    try:
        value = st.secrets.get(key)

        if value is not None and str(value).strip():
            return str(value).strip()

    except Exception:
        pass

    value = os.getenv(key, default)

    if value is None:
        return default

    return str(value).strip()


BANK_ID = get_config(
    "HINDSIGHT_BANK_ID",
    "feedbackmind-product-feedback"
)

BASE_URL = get_config(
    "HINDSIGHT_BASE_URL",
    "https://api.hindsight.ai"
)

MODEL = "openai/gpt-oss-120b"

GROQ_API_KEY = get_config("GROQ_API_KEY")
HINDSIGHT_API_KEY = get_config("HINDSIGHT_API_KEY")


# ================= TEMPORARY KEY DIAGNOSTICS =================

def key_fingerprint(key):
    if not key:
        return "MISSING"

    return hashlib.sha256(
        key.strip().encode()
    ).hexdigest()[:12]


st.write(
    "Groq key loaded:",
    bool(GROQ_API_KEY)
)

st.write(
    "Groq key fingerprint:",
    key_fingerprint(GROQ_API_KEY)
)

st.write(
    "Groq key has surrounding whitespace:",
    bool(GROQ_API_KEY) and GROQ_API_KEY != GROQ_API_KEY.strip()
)

st.write(
    "Hindsight key loaded:",
    bool(HINDSIGHT_API_KEY)
)

st.write(
    "Hindsight key fingerprint:",
    key_fingerprint(HINDSIGHT_API_KEY)
)


# ================= VALIDATE CONFIGURATION =================

missing_keys = []

if not GROQ_API_KEY:
    missing_keys.append("GROQ_API_KEY")

if not HINDSIGHT_API_KEY:
    missing_keys.append("HINDSIGHT_API_KEY")

if missing_keys:
    st.error(
        "Missing required API secret(s): "
        + ", ".join(missing_keys)
    )

    st.info(
        "Open Streamlit Cloud → App Settings → Secrets "
        "and configure your API keys."
    )

    st.stop()


# ================= GROQ CLIENT =================

@st.cache_resource
def get_groq(api_key):
    return Groq(api_key=api_key)


groq = get_groq(GROQ_API_KEY)


def ask_groq(system_prompt, user_prompt):

    response = groq.chat.completions.create(
        model=MODEL,
        messages=[
            {
                "role": "system",
                "content": system_prompt
            },
            {
                "role": "user",
                "content": user_prompt
            }
        ],
        temperature=0.3
    )

    return response.choices[0].message.content or ""


# ================= HINDSIGHT INTEGRATION =================

executor = ThreadPoolExecutor(max_workers=1)


def hindsight_worker(operation, kwargs):

    async def execute():

        client = Hindsight(
            base_url=BASE_URL,
            api_key=HINDSIGHT_API_KEY
        )

        try:

            if operation == "recall":

                result = await client.arecall(**kwargs)

                return [
                    item.text
                    for item in result.results
                    if item.text
                ]

            elif operation == "retain":

                return await client.aretain(**kwargs)

        finally:

            await client.aclose()

    return asyncio.run(execute())


def run_hindsight(operation, **kwargs):

    future = executor.submit(
        hindsight_worker,
        operation,
        kwargs
    )

    return future.result(timeout=90)


def recall_memories(query, budget="high"):

    return run_hindsight(
        "recall",
        bank_id=BANK_ID,
        query=query,
        budget=budget
    )


def save_memory(content):

    return run_hindsight(
        "retain",
        bank_id=BANK_ID,
        content=content
    )


# ================= JSON HELPER =================

def extract_json(response):

    cleaned = response.strip()

    cleaned = cleaned.replace("```json", "")
    cleaned = cleaned.replace("```", "").strip()

    start = cleaned.find("{")
    end = cleaned.rfind("}")

    if start == -1 or end == -1:
        raise ValueError("No valid JSON returned by Groq.")

    return json.loads(cleaned[start:end + 1])


# ================= HEADER =================

st.title("🧠 FeedbackMind AI")

st.subheader(
    "AI-Powered Customer Feedback Intelligence"
)

st.caption(
    "Powered by Groq AI and Hindsight Persistent Memory"
)

st.write(
    "Transform customer feedback into intelligent "
    "business decisions using AI and persistent memory."
)

st.divider()


# ================= NAVIGATION =================

tab1, tab2, tab3, tab4 = st.tabs([
    "📩 Submit Feedback",
    "📊 AI Insights",
    "🧠 Memory Timeline",
    "📈 Analytics"
])


# ==================================================
# TAB 1: SUBMIT FEEDBACK
# ==================================================

with tab1:

    st.header("📩 Customer Feedback")

    customer = st.text_input(
        "Customer name or ID",
        placeholder="CUST101"
    )

    feedback = st.text_area(
        "Enter customer feedback",
        placeholder="Tell us about your experience...",
        height=150
    )

    if st.button("Analyze Feedback", type="primary"):

        if not feedback.strip():

            st.warning("Please enter feedback.")

        else:

            try:

                with st.spinner("Retrieving previous memories..."):

                    previous = recall_memories(
                        feedback,
                        budget="mid"
                    )

                previous_text = (
                    "\n\n".join(previous)
                    if previous
                    else "No previous memories found."
                )

                with st.spinner("Groq AI analyzing feedback..."):

                    analysis = ask_groq(
                        """
                        You are FeedbackMind AI.

                        Analyze customer feedback.

                        Provide:
                        1. Sentiment
                        2. Main issue
                        3. Priority: High, Medium or Low
                        4. Is this a recurring issue?
                        5. Comparison with previous memories
                        6. Recommended action

                        Do not invent historical information.
                        """,
                        f"""
                        Customer: {customer or 'Anonymous'}

                        New feedback:
                        {feedback}

                        Previous memories:
                        {previous_text}
                        """
                    )

                with st.spinner("Saving to Hindsight memory..."):

                    save_memory(
                        f"""
                        Customer: {customer or 'Anonymous'}
                        Feedback: {feedback}
                        AI Analysis: {analysis}
                        """
                    )

                st.success(
                    "Feedback analyzed and saved successfully!"
                )

                st.subheader("🤖 AI Analysis")
                st.markdown(analysis)

                with st.expander("Previous Memories"):
                    st.write(previous_text)

            except Exception as e:

                st.error(
                    f"Feedback processing failed: {e}"
                )

                with st.expander("Technical Details"):
                    st.code(traceback.format_exc())


# ==================================================
# TAB 2: AI INSIGHTS
# ==================================================

with tab2:

    st.header("📊 Product Feedback Insights")

    question = st.text_input(
        "Ask about customer feedback",
        value="What are the most common customer problems?"
    )

    if st.button("Generate Insights", type="primary"):

        try:

            with st.spinner("Retrieving customer memories..."):

                memories = recall_memories(
                    question,
                    budget="high"
                )

            if not memories:

                st.info(
                    "No memories found. Submit feedback first."
                )

            else:

                with st.spinner("Generating AI insights..."):

                    result = ask_groq(
                        """
                        You are a senior product strategy analyst.

                        Analyze customer memories.

                        Identify:
                        1. Common problems
                        2. Recurring complaints
                        3. Sentiment patterns
                        4. Unresolved issues
                        5. Product improvements
                        6. Business recommendations

                        Use evidence from memories.
                        """,
                        f"""
                        Question: {question}

                        Customer memories:
                        {' '.join(memories[:40])}
                        """
                    )

                st.success(
                    f"Analyzed {len(memories)} memories."
                )

                st.subheader("📈 AI Insights")
                st.markdown(result)

                with st.expander("Retrieved Memories"):

                    for i, memory in enumerate(memories, 1):

                        st.markdown(f"**Memory {i}**")
                        st.write(memory)

        except Exception as e:

            st.error(
                f"Could not generate insights: {e}"
            )

            with st.expander("Technical Details"):
                st.code(traceback.format_exc())


# ==================================================
# TAB 3: MEMORY TIMELINE
# ==================================================

with tab3:

    st.header("🧠 Hindsight Memory Timeline")

    st.write(
        "Explore historical customer experiences "
        "stored in persistent memory."
    )

    timeline_question = st.text_input(
        "Search remembered experiences",
        value=(
            "Summarize previous customer feedback "
            "and recurring issues"
        ),
        key="timeline_question"
    )

    if st.button("Recall Memories", type="primary"):

        try:

            with st.spinner("Retrieving Hindsight memories..."):

                memories = recall_memories(
                    timeline_question,
                    budget="high"
                )

            if memories:

                st.success(
                    f"Retrieved {len(memories)} memories."
                )

                for i, memory in enumerate(memories, 1):

                    with st.expander(f"Memory {i}"):

                        st.write(memory)

            else:

                st.info("No matching memories found.")

        except Exception as e:

            st.error(
                f"Memory retrieval failed: {e}"
            )

            with st.expander("Technical Details"):
                st.code(traceback.format_exc())


# ==================================================
# TAB 4: ANALYTICS
# ==================================================

with tab4:

    st.header("📈 Customer Feedback Analytics")

    st.write(
        "Understand customer complaints, sentiment "
        "and recurring product issues."
    )

    if st.button("Refresh Analytics", type="primary"):

        st.session_state["run_analytics"] = True

    if st.session_state.get("run_analytics", False):

        try:

            with st.spinner("Retrieving customer memories..."):

                memories = recall_memories(
                    """
                    Customer complaints, positive feedback,
                    negative feedback, PDF upload failures,
                    application crashes, recurring issues,
                    product suggestions and customer experiences.
                    """,
                    budget="high"
                )

            if not memories:

                st.info(
                    "No memories available. Submit feedback first."
                )

            else:

                all_text = " ".join(memories).lower()

                # KPI METRICS

                st.subheader("Key Performance Indicators")

                c1, c2, c3 = st.columns(3)

                c1.metric(
                    "Memories Retrieved",
                    len(memories)
                )

                c2.metric(
                    "Upload Issue Mentions",
                    sum(
                        "upload" in m.lower()
                        for m in memories
                    )
                )

                customer_ids = {
                    cid for cid in [
                        "CUST101",
                        "CUST205",
                        "CUST301"
                    ]
                    if cid.lower() in all_text
                }

                c3.metric(
                    "Customer References",
                    len(customer_ids)
                )

                st.divider()

                # RECURRING ISSUES

                st.subheader("🔍 Recurring Issues")

                issue_counts = {
                    "PDF Upload": sum(
                        any(
                            word in m.lower()
                            for word in ["pdf", "upload"]
                        )
                        for m in memories
                    ),

                    "Application Crashes": sum(
                        "crash" in m.lower()
                        for m in memories
                    ),

                    "Compression": sum(
                        "compression" in m.lower()
                        for m in memories
                    ),

                    "QA Testing": sum(
                        "qa" in m.lower()
                        for m in memories
                    ),

                    "Monitoring": sum(
                        "monitoring" in m.lower()
                        for m in memories
                    )
                }

                st.bar_chart(issue_counts)

                st.divider()

                # SENTIMENT ANALYSIS

                st.subheader("😊 AI Sentiment Overview")

                selected_memories = memories[:40]

                sentiment_counts = {
                    "Positive": 0,
                    "Negative": 0,
                    "Neutral": 0
                }

                try:

                    with st.spinner(
                        "Groq AI classifying sentiment..."
                    ):

                        sentiment_response = ask_groq(
                            """
                            Classify each customer memory.

                            Labels: Positive, Negative, Neutral.

                            Return ONLY JSON:
                            {
                                "sentiments": [
                                    {
                                        "memory_index": 0,
                                        "sentiment": "Negative"
                                    }
                                ]
                            }

                            Include one result per memory.
                            Do not return markdown.
                            """,
                            json.dumps(selected_memories)
                        )

                        sentiment_data = extract_json(
                            sentiment_response
                        )

                        for item in sentiment_data.get(
                            "sentiments", []
                        ):

                            label = str(
                                item.get("sentiment", "")
                            ).strip().capitalize()

                            if label in sentiment_counts:
                                sentiment_counts[label] += 1

                    st.bar_chart(sentiment_counts)

                    st.caption(
                        "AI-classified customer memories."
                    )

                except Exception as sentiment_error:

                    st.warning(
                        "Sentiment analysis unavailable: "
                        f"{sentiment_error}"
                    )

                st.divider()

                # PRODUCT RECOMMENDATIONS

                st.subheader("💡 Product Recommendations")

                with st.spinner("Generating recommendations..."):

                    recommendations = ask_groq(
                        """
                        You are a senior product improvement analyst.

                        Analyze customer memories.

                        Provide:
                        1. Major product problems
                        2. Possible root causes
                        3. Recommended product fixes
                        4. Priority levels
                        5. Customer experience improvements

                        Be practical and evidence-based.
                        Do not invent facts.
                        """,
                        "\n\n".join(selected_memories)
                    )

                st.markdown(recommendations)

        except Exception as e:

            st.error(f"Analytics error: {e}")

            with st.expander("Technical Error Details"):
                st.code(traceback.format_exc())


# ==================================================
# FOOTER
# ==================================================

st.divider()

st.markdown("### 🧠 FeedbackMind AI")

st.caption(
    "Powered by Groq AI + Hindsight Persistent Memory"
)

st.caption(
    "Intelligent Customer Feedback. Smarter Decisions."
)
