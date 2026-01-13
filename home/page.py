import streamlit as st
import plotly.express as px
from movies.service import MovieService


def show_home():

    movie_service = MovieService()
    movie_stats = movie_service.get_movie_stats()

    # Pega o nome do session_state ou usa 'Usuário' como padrão
    username = st.session_state.get('username', 'Usuário')
    st.title('Bem-vindo ao Flix App!')
    st.write(f"Olá **{username}**, esta é a página inicial.")
    st.write('Navegue pelos filmes, atores e avaliações usando o menu ao lado.')

    if len(movie_stats['movies_by_genre']) > 0:
        st.subheader('Distribuição de Filmes por Gênero:')
        fig = px.pie(
            movie_stats['movies_by_genre'],
            values='count',
            names='genre__name',
            title='Filmes por Gênero',
        )
        st.plotly_chart(fig)

    st.subheader('Estatísticas de Filmes Cadastrados:')
    st.write(movie_stats['total_movies'])

    st.subheader('Quantidade de filmes por gênero:')
    for genre in movie_stats['movies_by_genre']:
        st.write(f"- {genre['genre__name']}: {genre['count']}")

    st.subheader('Total de Avaliações:')
    st.write(movie_stats['total_reviews'])

    st.subheader('Média de Avaliações:')
    st.write(movie_stats['average_stars'])
