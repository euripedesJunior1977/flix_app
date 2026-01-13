import streamlit as st
import pandas as pd
from st_aggrid import AgGrid
from genres.service import GenreService


def show_genres():

    genre_service = GenreService()
    genres = genre_service.get_genres()

    if genres:
        st.write('Lista de Gêneros')
        genres_df = pd.json_normalize(genres)
        AgGrid(
            data=genres_df,
            reload_data=True,
            key='genres_grid',
        )
    else:
        st.warning('Nenhum gênero encontrado.')

    st.title('Adicionar Novo Gênero')
    genre_name = st.text_input('Nome do Gênero')
    if st.button('Adicionar Gênero'):
        new_genre = genre_service.create_genre(
            name=genre_name,
        )
        if new_genre:
            st.success(f'Gênero "{genre_name}" adicionado com sucesso!')
            st.rerun()
        else:
            st.error('Erro ao adicionar o gênero.')
