import streamlit as st
import pandas as pd 
 # python -m streamlit run app.py


# --------------------------------------------------------------------------------------------------- Sidebar
st.sidebar.image("logo.png")
st.sidebar.title("Block Save")

produtos = ['Logo', 'Joelheira', 'Manguito', 'Camisa seleção' , 'Bola Penalty 8.0']

opcao = st.sidebar.selectbox("Escolha o que você deseja comprar", produtos)

carrinho = []
# ---------------------------------------------------------------------------------------------------- Principal

st.title('Block Save - Equipamentos de Vôlei')

st.image(f"{opcao}.png") 

if opcao == "Manguito":
    valor = 25.00

elif opcao == "Joelheira":
    valor = 50.00

elif opcao == "Camisa seleção":
    valor = 100.00

elif opcao == "Bola Penalty 8.0":
    valor = 190.00





if st.button('Calcular'):
    valor = float(valor)

    total_valor = valor

st.warning(f'{opcao} custa R${total_valor:.2f}')