import streamlit as st
import time

knowledge_base = {
    "horario": "Nosso horário de atendimento é de segunda a sexta, das 9h às 18h.",
    "endereco": "Nossa loja física fica na Rua das Flores, 123, Bairro Centro.",
    "troca": "Você pode realizar a troca de produtos em até 30 dias após a compra, apresentando a nota fiscal. Consulte a nossa política de trocas completa em nosso site.",
    "status_pedido": "Para verificar o status do seu pedido, por favor, informe o número do seu pedido.",
    "ola": "Olá! Em que posso ajudar?",
    "oi": "Oi! Como posso te ajudar hoje?"
}

def get_bot_response(user_input):
    processed_input = user_input.lower()
    for key in knowledge_base:
        if key in processed_input:
            return knowledge_base[key]
    return "Desculpe, não entendi sua pergunta. Por favor, reformule ou aguarde um atendente humano."

st.title("Assistente Virtual para Vendas")
st.caption("Este é um protótipo de um agente reativo, focado em automatizar respostas para perguntas frequentes.")

if "messages" not in st.session_state:
    st.session_state.messages = [{"role": "assistant", "content": "Olá! Sou um assistente virtual. Como posso te ajudar hoje?"}]

for message in st.session_state.messages:
    with st.chat_message(message["role"]):
        st.markdown(message["content"])

if prompt := st.chat_input("Pergunte sobre horário, endereço, trocas ou status do pedido..."):
    st.session_state.messages.append({"role": "user", "content": prompt})
    with st.chat_message("user"):
        st.markdown(prompt)

    assistant_response = get_bot_response(prompt)

    with st.chat_message("assistant"):
        message_placeholder = st.empty()
        full_response = ""
        for chunk in assistant_response.split():
            full_response += chunk + " "
            time.sleep(0.05)
            message_placeholder.markdown(full_response + "▌")
        message_placeholder.markdown(full_response)
        
    st.session_state.messages.append({"role": "assistant", "content": full_response})