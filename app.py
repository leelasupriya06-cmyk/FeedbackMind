
import os
import json
import streamlit as st
from dotenv import load_dotenv
from groq import Groq
from hindsight_client import Hindsight

# --------------------------------------------------
# CONFIGURATION
# --------------------------------------------------

load_dotenv()

st.set_page_config(
    page_title="FeedbackMind AI",
    page_icon="🧠",
    layout="wide"
)

BANK_ID = os.getenv(
    "HINDSIGHT_BANK_ID",
    "feedbackmind-product-feedback"
)

MODEL = "openai/gpt-oss-120b"

# --------------------------------------------------
# CLIENT CONNECTIONS
# --------------------------------------------------

@st.cache_resource
def get_clients():
    groq = Groq(
        api_key=os.getenv("GROQ_API_KEY")
    )

    hindsight = Hindsight(
        base_url=os.getenv(
            "HINDSIGHT_BASE_URL",
            "https://api.hindsight.ai"
        ),
        api_key=os.getenv("HINDSIGHT_API_KEY")
    )

    return groq, hindsight


if not os.getenv("GROQ_API_KEY"):
    st.error("GROQ_API_KEY is missing from .env")
    st.stop()

if not os.getenv("HINDSIGHT_API_KEY"):
    st.error("HINDSIGHT_API_KEY is missing from .env")
    st.stop()

try:
    groq, hindsight = get_clients()
except Exception:
    st.error(
        "Could not initialize AI services. "
        "Please check your API configuration."
    )
    st.stop()


# --------------------------------------------------
# HELPER FUNCTIONS
# --------------------------------------------------

def call_groq(system_prompt, user_prompt, temperature=0.3):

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
        temperature=temperature
    )

    return response.choices[0].message.content


def get_memories(query, budget="high"):

    result = hindsight.recall(
        bank_id=BANK_ID,
        query=query,
        budget=budget
    )

    return [
        item.text
        for item in result.results
        if item.text
    ]


def analyze_feedback(customer, feedback, previous):

    system_prompt = """
    You are FeedbackMind AI, an intelligent customer feedback analyst.

    Analyze the new customer feedback and historical memories.

    Identify:
    1. Sentiment: Positive, Negative or Neutral.
    2. Main issue.
    3. Priority: High, Medium or Low.
    4. Whether the issue is recurring.
    5. Evidence from previous feedback.
    6. Recommended action.

    Do not invent historical events.
    Clearly distinguish confirmed evidence from assumptions.
    """

    user_prompt = f"""
    Customer: {customer or "Anonymous"}

    New feedback:
    {feedback}

    Previous relevant memories:
    {previous}

    Provide a clear, structured analysis.
    """

    return call_groq(system_prompt, user_prompt)


# --------------------------------------------------
# HEADER
# --------------------------------------------------

st.title("🧠 FeedbackMind AI")

st.caption(
    "AI-powered customer feedback intelligence "
    "with persistent memory"
)

st.markdown("""
FeedbackMind remembers previous customer experiences,
identifies recurring problems and transforms feedback
into actionable product intelligence.
""")

# --------------------------------------------------
# NAVIGATION
# --------------------------------------------------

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

    st.subheader("Customer Feedback")

    customer = st.text_input(
        "Customer name or ID"
    )

    feedback = st.text_area(
        "Enter customer feedback",
        placeholder="Tell us about your experience..."
    )

    if st.button(
        "Analyze Feedback",
        type="primary"
    ):

        if not feedback.strip():

            st.warning("Please enter feedback.")

        else:

            try:

                with st.spinner(
                    "Retrieving memories and analyzing feedback..."
                ):

                    previous_memories = get_memories(
                        feedback,
                        budget="mid"
                    )

                    previous_text = (
                        "\n".join(previous_memories)
                        if previous_memories
                        else "No previous relevant feedback found."
                    )

                    analysis = analyze_feedback(
                        customer,
                        feedback,
                        previous_text
                    )

                    # Save the new interaction.
                    hindsight.retain(
                        bank_id=BANK_ID,
                        content=f"""
                        Customer: {customer or "Anonymous"}
                        Feedback: {feedback}
                        AI Analysis: {analysis}
                        """
                    )

                st.success(
                    "Feedback analyzed and saved to Hindsight!"
                )

                st.markdown("### 🤖 AI Analysis")

                st.write(analysis)

                with st.expander("Previous relevant memories"):

                    st.write(previous_text)

            except Exception as e:

                st.error(
                    f"Feedback processing failed: {e}"
                )


# ==================================================
# TAB 2: AI INSIGHTS
# ==================================================

with tab2:

    st.subheader("Product Feedback Insights")

    question = st.text_input(
        "Ask about customer feedback",
        value="What are the most common customer problems?"
    )

    if st.button("Generate Insights"):

        try:

            with st.spinner(
                "Retrieving memories and generating insights..."
            ):

                memories = get_memories(
                    question,
                    budget="high"
                )

                if not memories:

                    st.info(
                        "No feedback memories found yet. "
                        "Submit feedback first."
                    )

                else:

                    memory_text = "\n\n".join(
                        memories[:40]
                    )

                    insights = call_groq(
                        """
                        You are a senior product strategy analyst.

                        Analyze historical customer feedback.

                        Identify:
                        - Recurring themes
                        - Customer sentiment patterns
                        - Unresolved problems
                        - Product improvement opportunities
                        - Actionable recommendations

                        Use evidence from the memories.
                        Do not invent customer experiences.
                        """,
                        f"""
                        Question: {question}

                        Historical customer memories:
                        {memory_text}
                        """
                    )

                    st.markdown("### 📈 AI Insights")

                    st.write(insights)

        except Exception as e:

            st.error(
                f"Could not generate insights: {e}"
            )


# ==================================================
# TAB 3: MEMORY TIMELINE
# ==================================================

with tab3:

    st.subheader("🧠 Hindsight Memory Timeline")

    st.write(
        "Explore previous customer feedback and "
        "discover what FeedbackMind remembers."
    )

    timeline_question = st.text_input(
        "Search remembered customer experiences",
        value=(
            "Summarize all previous customer feedback "
            "and recurring issues"
        ),
        key="timeline_question"
    )

    if st.button(
        "Recall Memories",
        key="recall_timeline"
    ):

        try:

            with st.spinner(
                "Retrieving memories from Hindsight..."
            ):

                timeline = get_memories(
                    timeline_question,
                    budget="high"
                )

            if timeline:

                st.success(
                    f"Retrieved {len(timeline)} relevant memories"
                )

                for i, memory in enumerate(
                    timeline,
                    start=1
                ):

                    with st.expander(
                        f"Memory {i}",
                        expanded=True
                    ):

                        st.write(memory)

            else:

                st.info("No matching memories found.")

        except Exception as e:

            st.error(
                f"Memory retrieval failed: {e}"
            )


# ==================================================
# TAB 4: ANALYTICS
# ==================================================

with tab4:

    st.subheader("📈 Customer Feedback Analytics")

    st.write(
        "Understand customer problems through "
        "persistent AI memory."
    )

    if st.button(
        "Refresh Analytics",
        type="primary"
    ):

        st.session_state["refresh_analytics"] = True

    try:

        with st.spinner(
            "Analyzing customer memory..."
        ):

            memories = get_memories(
                "Customer complaints, positive feedback, "
                "negative feedback, recurring issues "
                "and product feedback",
                budget="high"
            )

        if not memories:

            st.info(
                "No customer memories available. "
                "Submit feedback first."
            )

        else:

            all_text = " ".join(memories).lower()

            # ------------------------------------------
            # KPI METRICS
            # ------------------------------------------

            st.success(
                f"Analyzed {len(memories)} recalled memories"
            )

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
                customer_id
                for customer_id in [
                    "CUST101",
                    "CUST205",
                    "CUST301"
                ]
                if customer_id.lower() in all_text
            }

            c3.metric(
                "Known Customer References",
                len(customer_ids)
            )

            st.divider()

            # ------------------------------------------
            # RECURRING ISSUES
            # ------------------------------------------

            st.subheader("🔍 Recurring Issues")

            issue_counts = {
                "Image upload crashes": sum(
                    "crash" in m.lower()
                    for m in memories
                ),

                "Upload compression": sum(
                    "compression" in m.lower()
                    for m in memories
                ),

                "QA testing": sum(
                    "qa" in m.lower()
                    for m in memories
                ),

                "Customer communication": sum(
                    "communication" in m.lower()
                    for m in memories
                ),

                "Crash monitoring": sum(
                    "monitoring" in m.lower()
                    for m in memories
                )
            }

            st.bar_chart(issue_counts)

            st.divider()

            # ------------------------------------------
            # AI SENTIMENT ANALYSIS
            # ------------------------------------------

            st.subheader("😊 AI Sentiment Overview")

            with st.spinner(
                "Groq is classifying customer sentiment..."
            ):

                sentiment_response = call_groq(
                    """
                    You are a customer feedback sentiment classifier.

                    Classify each supplied memory independently.

                    Allowed categories:
                    Positive, Negative, Neutral.

                    Return ONLY valid JSON:
                    {
                      "sentiments": [
                        {
                          "memory_index": 0,
                          "sentiment": "Negative"
                        }
                      ]
                    }

                    Include one result per supplied memory.
                    Do not invent information.
                    """,
                    json.dumps(memories[:40]),
                    temperature=0
                )

                # Extract JSON if the model adds code fences.
                cleaned = sentiment_response.strip()

                if cleaned.startswith("```"):

                    cleaned = cleaned.split(
                        "\n",
                        1
                    )[1].rsplit(
                        "```",
                        1
                    )[0].strip()

                sentiment_data = json.loads(cleaned)

                counts = {
                    "Positive": 0,
                    "Negative": 0,
                    "Neutral": 0
                }

                for item in sentiment_data["sentiments"]:

                    label = item.get("sentiment")

                    if label in counts:

                        counts[label] += 1

                st.bar_chart(counts)

                st.caption(
                    "Groq-generated sentiment indicators "
                    "from up to 40 recalled memories."
                )

            st.divider()

            # ------------------------------------------
            # DYNAMIC PRODUCT RECOMMENDATIONS
            # ------------------------------------------

            st.subheader("💡 AI Product Recommendations")

            with st.spinner(
                "Generating product recommendations..."
            ):

                recommendations = call_groq(
                    """
                    You are a senior product improvement analyst.

                    Analyze the supplied customer memories.

                    Identify:
                    1. Recurring problems.
                    2. Root causes when supported by evidence.
                    3. Practical product improvements.
                    4. Priority of each improvement.

                    Never invent customer complaints.
                    Clearly distinguish evidence from assumptions.
                    """,
                    (
                        "Analyze these customer memories:\n\n"
                        + "\n\n".join(memories[:40])
                    )
                )

                st.markdown(recommendations)

    except json.JSONDecodeError:

        st.error(
            "Groq returned an invalid sentiment format. "
            "Please refresh analytics and retry."
        )

    except Exception as e:

        st.error(
            f"Analytics error: {e}"
        )


# ==================================================
# FOOTER
# ==================================================

st.divider()

st.caption(
    "FeedbackMind AI | Powered by Groq and Hindsight"
)

