import pandas as pd
import streamlit as st
from movies.service import MovieService
from st_aggrid import AgGrid
from reviews.service import ReviewService


def show_reviews():
    review_service = ReviewService()
    reviews = review_service.get_reviews()
    if reviews:
        st.write('Lista de Avaliações')

        reviews_df = pd.json_normalize(reviews)

        AgGrid(
            data=reviews_df,
            reload_data=True,
            key='reviews_grid',
        )
    else:
        st.warning('Nenhuma avaliação encontrada.')

    st.title('Adicionar Nova Avaliação')

    movie_service = MovieService()
    movies = movie_service.get_movies()
    movie_titles = {movie['title']: movie['id'] for movie in movies}
    selected_movie_title = st.selectbox('Filme', list(movie_titles.keys()))

    stars = st.number_input(
        label='Estrelas',
        min_value=1,
        max_value=5,
        step=1,
    )

    comment = st.text_area('Comentário')

    if st.button('Cadastrar Avaliação'):
        new_review = review_service.create_review(
            movie=movie_titles[selected_movie_title],
            stars=stars,
            comment=comment,
        )
        if new_review:
            st.rerun()
            st.success(f'Avaliação para o filme "{selected_movie_title}" cadastrada com sucesso!')
        else:
            st.error(f'Erro ao cadastrar a avaliação para o filme "{selected_movie_title}".')
