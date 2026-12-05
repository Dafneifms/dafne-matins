
import streamlit as st
import os

# TÍTULO PRINCIPAL
st.title("Meu Site Pessoal")
st.write("Bem-vindo(a) ao meu site pessoal!")

st.divider()

# SOBRE MIM
st.header("Sobre mim")
st.write("Meu nome é Dafne.")
st.write("Sou estudante de Informática.")
st.write("Gosto de dormir e de assistir series repetidamente.")

st.divider()

# IMAGEM
st.header("Minha imagem")

if os.path.exists("foto.jpg"):
    st.image("foto.jpg", width=250)
else:
    st.info("Adicione uma imagem chamada foto.jpg na pasta do projeto.")

st.divider()

# MEUS HOBBIES
st.header("Meus Hobbies")
st.write("Estas são algumas atividades de que gosto:")

st.write("Ouvir música")
st.write("Assistir filmes e séries")
st.write("Dormir")

st.divider()

# INTERATIVIDADE
st.header("Interatividade")

nome = st.text_input("Qual é o seu nome?")

if nome:
    st.write("Olá,", nome, "! Seja bem-vindo(a) ao meu site.")

st.divider()

# VERIFICAR IDADE
st.header("Verificação de idade")

idade = st.number_input(
    "Digite sua idade:",
    min_value=0,
    max_value=120,
    step=1
)

if st.button("Verificar idade"):
    if idade >= 18:
        st.success("Você é maior de idade!")
    else:
        st.warning("Você é menor de idade!")

st.divider()

# CONTATO
st.header("Entre em contato")

mensagem = st.text_area("Digite sua mensagem:")

if st.button("Enviar mensagem"):
    if mensagem:
        st.success("Mensagem registrada na página!")
        st.write("Mensagem:", mensagem)
    else:
        st.warning("Digite uma mensagem antes de enviar.")
