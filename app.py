import streamlit as st
import requests

st.title("🤖 AI Генератор идей")

st.sidebar.title("Меню")
st.sidebar.write("Введите тему и получите идеи")

topic = st.text_input("Введите тему:")

if st.button("Сгенерировать идеи"):
    
    if topic:
        
        url = "https://openrouter.ai/api/v1/chat/completions"
        
        headers = {
            "Authorization": "Bearer YOUR_API_KEY",
            "Content-Type": "application/json"
        }

        data = {
            "model": "openai/gpt-3.5-turbo",
            "messages": [
                {"role": "user", "content": f"Придумай 5 идей на тему: {topic}"}
            ]
        }

        response = requests.post(url, headers=headers, json=data)

        result = response.json()

        st.write(result["choices"][0]["message"]["content"])

    else:
        st.warning("Введите тему!")