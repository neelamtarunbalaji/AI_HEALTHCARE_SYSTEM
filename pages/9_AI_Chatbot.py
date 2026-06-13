import streamlit as st
import pandas as pd

from google import genai

from utils.config import GEMINI_API_KEY
from database.db import engine

client = genai.Client(
    api_key=GEMINI_API_KEY
)

st.title("🤖 AI Healthcare Assistant")

st.write(
    "Ask healthcare questions, symptoms, reports, appointments, and wellness advice."
)

# -------------------------------
# SESSION CHAT HISTORY
# -------------------------------

if "messages" not in st.session_state:
    st.session_state.messages = []

for message in st.session_state.messages:

    with st.chat_message(
        message["role"]
    ):
        st.markdown(
            message["content"]
        )

prompt = st.chat_input(
    "Ask your healthcare question..."
)

# -------------------------------
# CHATBOT RESPONSE
# -------------------------------

if prompt:

    st.session_state.messages.append(
        {
            "role": "user",
            "content": prompt
        }
    )

    with st.chat_message("user"):
        st.markdown(prompt)

    healthcare_prompt = f"""
You are an AI Healthcare Assistant.

Rules:
1. Explain symptoms and diseases.
2. Explain medical reports.
3. Provide healthy lifestyle guidance.
4. Help with appointments.
5. Never give a final diagnosis.
6. Always advise consulting a doctor for serious conditions.

User Question:
{prompt}
"""

    response = client.models.generate_content(
        model="gemini-2.5-flash",
        contents=healthcare_prompt
    )

    answer = response.text

    with st.chat_message(
        "assistant"
    ):
        st.markdown(answer)

    st.session_state.messages.append(
        {
            "role": "assistant",
            "content": answer
        }
    )

    # -------------------------------
    # SAVE TO DATABASE
    # -------------------------------

    safe_prompt = prompt.replace("'", "''")
    safe_answer = answer.replace("'", "''")

    query = f"""
    INSERT INTO chatbot_history
    (
        user_message,
        bot_response
    )
    VALUES
    (
        '{safe_prompt}',
        '{safe_answer}'
    )
    """

    with engine.begin() as conn:
        conn.exec_driver_sql(query)

# -------------------------------
# CHAT HISTORY
# -------------------------------

st.divider()

st.subheader("📜 Previous Conversations")

history = pd.read_sql(
    """
    SELECT
        chat_id,
        user_message,
        created_at
    FROM chatbot_history
    ORDER BY chat_id DESC
    LIMIT 20
    """,
    engine
)

st.dataframe(
    history,
    use_container_width=True
)