import streamlit as st

# ---------------------- SIDEBAR
st.sidebar.title('Alfa Automóveis - Aluguel de Carros')

carros = ['Tesla', 'Lamborghini', 'Ferrari', 'Porsche']

carro = st.sidebar.selectbox('Escolha seu carro:', carros)

# ---------------------- BODY
st.title('Prime Wheels - Aluguel de Carros')
st.image(f'{carro}.png')
st.write(f'Você alugou o {carro}')

dias = st. text_input(f'Quantos dias voçê ficou com o {carro}?')
km = st.text_input(f'Quantos km você rodou com o {carro}?')

if carro == 'Tesla':
    diaria = 2500
    
elif carro == 'Lamborghini':
    diaria = 3000

elif carro == 'Ferrari':
    diaria = 2900

elif carro == 'Porsche':
    diaria = 1700

if st.button('Calcular'): 
    dias = int(dias)
    km = float(km)

    total = (diaria) * (km * 0.15)
    st.warning(f'Você alugou o {carro} por {dias} dias e rodou {km} km. O total pagar é R${total}. ')