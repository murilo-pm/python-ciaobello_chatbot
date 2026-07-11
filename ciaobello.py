# titulo -> ciao bello
# input do chat
# a cada mensagem enviada:
    # deve-se mostrar a mensagem que o usuario enviou no chat
    # a mensagem deve ser enviada para a IA responder
    # a resposta da IA também deve ser exibida

# streamlit - frontend e backend
# python -m streamlit run ciaobello.py
# localhost:8501

import streamlit as st
from openai import OpenAI

# modelo = OpenAI(api_key="eccola") #chave da API aqui

import os
from openai import OpenAI

modelo = OpenAI(api_key=os.getenv("OPENAI_API_KEY")) #chiave della API qui ma nascosta

st.write("#### Ciao, Bello") # markdown

# session_state = memoria di streamlit
if not "lista_mensagens" in st.session_state:
    st.session_state["lista_mensagens"] = []

# aggiunre un messsagio
# st.session_state["lista_mensagens"].append(mensagem)

# exibir o histórico de mensagens
for mensagem in st.session_state["lista_mensagens"]:
    role = mensagem["role"]
    content = mensagem["content"]
    st.chat_message(role).write(content)

mensagem_usuario = st.chat_input("Escreva sua mensagem aqui")

if mensagem_usuario:
    # user -> ser humano
    # assistant -> inteligencia artificial
    st.chat_message("user").write(mensagem_usuario)
    mensagem = {"role": "user", "content": mensagem_usuario}
    st.session_state["lista_mensagens"].append(mensagem)

    # resposta da IA
    resposta_modelo = modelo.chat.completions.create(
        messages=st.session_state["lista_mensagens"],
        model="gpt-4o"
    )
    
    resposta_ia = resposta_modelo.choices[0].message.content

    # exibir a resposta da IA na tela
    st.chat_message("assistant").write(resposta_ia)
    mensagem_ia = {"role": "assistant", "content": resposta_ia}
    st.session_state["lista_mensagens"].append(mensagem_ia)