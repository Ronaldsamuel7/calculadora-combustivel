import streamlit as st
etanol = 0.0
gasolina = 0.0
st.title('Calculadora de combustivel⛽')
st.subheader('Meu primeiro programa no streamlit😁✌️')
st.subheader('Ronald Samuel Pereira dos Santos')

try:
    etanol = st.number_input('Digite o valor do Etanol', min_value=0.0)
    gasolina = st.number_input('Digite o valor da gasolina', min_value=0.0)
    resultado =etanol/gasolina

    if resultado >=0.70:
       preferencia = 'abasteça com etanol chefia⛽✅'
    else:
        preferencia = 'abasteça com casolina chefia⛽✅'
except ZeroDivisionError:
    print('-' * 10)

if st.button('Calcular'):
    #resultado =etanol/gasolina
    st.success (preferencia) 