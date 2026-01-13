import pandas as pd
import streamlit as st
from datetime import datetime
from st_aggrid import AgGrid
from actors.service import ActorService


def show_actors():
    actor_service = ActorService()
    actors = actor_service.get_actors()

    if actors:
        st.write('Lista de Atores')
        actor_df = pd.json_normalize(actors)
        AgGrid(
            data=actor_df,
            reload_data=True,
            key='actors_grid',
        )
    else:
        st.warning('Nenhum ator encontrado.')

    st.title('Adicionar Novo Ator')
    actor_name = st.text_input('Nome do Ator')
    birthday = st.date_input(
        label='Data de Nascimento',
        value=datetime.today(),
        min_value=datetime(1900, 1, 1),
        max_value=datetime.today(),
        format='DD/MM/YYYY',
    )
    nationality_dropdown = ['US', 'BR', 'UK', 'CA', 'AU', 'FR', 'DE', 'IN', 'JP', 'CN']
    nationality = st.selectbox(
        label='Nacionalidade',
        options=nationality_dropdown,
    )

    if st.button('Adicionar Ator'):
        new_actor = actor_service.create_actor(
            name=actor_name,
            birthday=birthday,
            nationality=nationality,
        )
        if new_actor:
            st.success(f'Ator "{actor_name}" adicionado com sucesso!')
            st.rerun()
        else:
            st.error('Erro ao adicionar o ator.')
