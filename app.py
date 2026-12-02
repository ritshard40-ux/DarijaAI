import os
import streamlit as st
from anthropic import Anthropic, APIConnectionError, APIStatusError, AuthenticationError, RateLimitError

APP_NAME = "DarijaAI"
DEFAULT_MODEL = os.getenv("ANTHROPIC_MODEL", "claude-opus-5-5")

st.set_page_config(
    page_title="DarijaAI — Moroccan Arabic AI Assistant",
    page_icon="🇲🇦",
    layout="centered",
)

SYSTEM_PROMPT = """
You are DarijaAI, a helpful AI assistant for Arabic-speaking users, especially
people who speak Moroccan Darija (الدارجة المغربية).
Reply in the language and dialect selected by the user. If Moroccan Darija is
selected, use natural, respectful Moroccan Darija. If Modern Standard Arabic is
selected, use clear Arabic. If English or French is selected, use that language.
Be accurate, friendly, and clear. If you are unsure, say so. Do not invent facts.
For medical, legal, financial, or safety-critical questions, provide general
information and encourage consulting a qualified professional.
"""

st.title("🇲🇦 DarijaAI")
st.caption("مساعدك الذكي بالعربية والدارجة المغربية · Your open-source AI assistant")

with st.sidebar:
    st.header("الإعدادات | Settings")
    language = st.selectbox(
        "لغة الإجابة | Response language",
        ["الدارجة المغربية", "العربية الفصحى", "English", "Français"],
        index=0,
    )
    task = st.selectbox(
        "نوع المساعدة | Help mode",
        ["محادثة عامة", "شرح وتعلّم", "ترجمة", "كتابة وتحسين النصوص"],
    )
    model = st.text_input("Claude model", value=DEFAULT_MODEL, help="Use a model available to your Anthropic API account.")
    st.divider()
    api_key = st.text_input(
        "Anthropic API key",
        type="password",
        value=st.secrets.get("ANTHROPIC_API_KEY", os.getenv("ANTHROPIC_API_KEY", "")),
        help="Your key is used only for this session. Never share it or commit it to GitHub.",
    )
    st.caption("ملاحظة: استعمال Claude API قد يتطلب حساباً ومفتاح API وفوترة منفصلة عن اشتراك Claude العادي.")
    if st.button("مسح المحادثة | Clear chat"):
        st.session_state.messages = []
        st.rerun()

if "messages" not in st.session_state:
    st.session_state.messages = []

for message in st.session_state.messages:
    with st.chat_message(message["role"]):
        st.markdown(message["content"])

task_instructions = {
    "محادثة عامة": "Answer the user's question helpfully.",
    "شرح وتعلّم": "Explain step by step in simple language and include a short example when useful.",
    "ترجمة": "Translate faithfully. Preserve the meaning and tone. If the target language is unclear, ask which language is wanted.",
    "كتابة وتحسين النصوص": "Help draft, rewrite, correct, or improve the user's text while preserving their intent.",
}

if prompt := st.chat_input("اكتب سؤالك هنا..."):
    st.session_state.messages.append({"role": "user", "content": prompt})
    with st.chat_message("user"):
        st.markdown(prompt)

    if not api_key:
        answer = "أضف مفتاح Anthropic API من خانة الإعدادات الجانبية لتبدأ المحادثة."
        with st.chat_message("assistant"):
            st.info(answer)
        st.session_state.messages.append({"role": "assistant", "content": answer})
    else:
        try:
            client = Anthropic(api_key=api_key)
            system = (
                SYSTEM_PROMPT
                + f"\nThe selected response language is: {language}.\n"
                + f"Current help mode: {task}. {task_instructions[task]}"
            )
            with st.chat_message("assistant"):
                with st.spinner("DarijaAI يفكر..."):
                    response = client.messages.create(
                        model=model.strip(),
                        max_tokens=1200,
                        system=system,
                        messages=[
                            {"role": item["role"], "content": item["content"]}
                            for item in st.session_state.messages
                        ],
                    )
                answer = "\n".join(
                    block.text for block in response.content if getattr(block, "type", None) == "text"
                ).strip()
                if not answer:
                    answer = "لم أتمكن من إنشاء إجابة نصية. حاول مرة أخرى."
                st.markdown(answer)
            st.session_state.messages.append({"role": "assistant", "content": answer})

        except AuthenticationError:
            st.error("مفتاح API غير صحيح أو غير مخوّل. تحقق من المفتاح في Anthropic Console.")
        except RateLimitError:
            st.error("تم تجاوز حد الطلبات أو الرصيد المتاح. تحقق من حدود وفوترة API.")
        except APIConnectionError:
            st.error("تعذر الاتصال بالخدمة. تحقق من اتصال الإنترنت وحاول مجدداً.")
        except APIStatusError as exc:
            st.error(f"حدث خطأ من واجهة Claude API (HTTP {exc.status_code}). تحقق من اسم النموذج وإعدادات حسابك.")
        except Exception as exc:
            st.error(f"حدث خطأ غير متوقع: {exc}")

st.divider()
st.caption("DarijaAI is an independent open-source project and is not an official Anthropic product.")
