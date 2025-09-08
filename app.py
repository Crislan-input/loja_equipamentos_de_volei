import streamlit as st
import pandas as pd 
 # python -m streamlit run app.py


# --------------------------------------------------------------------------------------------------- Sidebar
st.sidebar.image("logo.png")
st.sidebar.title("Block Save")

produtos = ['logo', 'Joelheira', 'Manguito', 'Camisa seleção' , 'Bola Penalty 8.0']

opcao = st.sidebar.selectbox("Escolha o que você deseja comprar", produtos)


# ---------------------------------------------------------------------------------------------------- Principal

st.title('Block Save - Equipamentos de Vôlei')

st.image(f"{opcao}.png")

quantidade = st.text_input(f"Quantas {opcao} você quer:")
if opcao == "Manguito":
    valor = 25.00

elif opcao == "Joelheira":
    valor = 50.00

elif opcao == "Camisa seleção":
    valor = 100.00

elif opcao == "Bola Penalty 8.0":
    valor = 190.00

elif opcao =='logo':
    valor = 0.00

if st.button('Calcular'):
     quantidade = int(quantidade)
     
     total_valor = quantidade * valor
     st.warning(f'O preço total de {quantidade} {opcao} e de R${total_valor}')
    

   