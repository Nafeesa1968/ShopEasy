import streamlit as st
import config
import llm
from rag import Retriever

st.set_page_config(page_title="ShopEasy Support Bot")
st.title("ShopEasy Support Bot")


@st.cache_resource
def get_retriever():
    return Retriever()


def show(message):
    with st.chat_message(message["role"]):
        st.write(message["content"])
        if "source" in message:
            st.caption(f"Source: {message['source']}")


retriever = get_retriever()
history = st.session_state.setdefault("history", [])
for message in history:
    show(message)

if question := st.chat_input("Ask about orders, delivery, returns..."):
    user = {"role": "user", "content": question}
    show(user)
    try:
        hits = retriever.search(question)
        reply = llm.answer(question, hits) if hits else config.FALLBACK
    except Exception as error:
        print(error)
        st.error("Sorry, something went wrong. Please try again.")
        st.stop()
    if config.FALLBACK.lower() in reply.lower().replace("’", "'"):
        reply, source = config.FALLBACK, "none"
    else:
        source = ", ".join(dict.fromkeys(h["source"] for h in hits))
    bot = {"role": "assistant", "content": reply, "source": source}
    show(bot)
    history += [user, bot]
