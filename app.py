import streamlit as st
from genres.page import show_genres
from home.page import show_home
from actors.page import show_actors
from login.page import show_login
from movies.page import show_movies
from reviews.pages import show_reviews


def main():
    if 'token' not in st.session_state:
        show_login()
    else:

        # Pega o nome do session_state ou usa 'Usuário' como padrão
        username = st.session_state.get('username', 'Usuário')

        # Exibição no Menu Lateral (Sidebar)
        st.sidebar.title("Menu")
        st.sidebar.markdown(f"👤 Logado como: **{username}**")

        menu_options = st.sidebar.selectbox(
            'Selecione uma opção',
            ['Início', 'Gêneros', 'Atores', 'Filmes', 'Avaliações']
        )

        st.markdown("""
            <style>
            /* Estiliza o botão dentro da sidebar */
            section[data-testid="stSidebar"] .stButton > button {
                background-color: #FF8C00; /* Laranja (DarkOrange) */
                color: white;
                border: none;
            }
            /* Efeito ao passar o mouse */
            section[data-testid="stSidebar"] .stButton > button:hover {
                background-color: #FF7F50; /* Laranja mais claro (Coral) */
                color: white;
                border: none;
            }
            </style>
            """, unsafe_allow_html=True)

        # Botão de Logout no final do menu lateral
        if st.sidebar.button("Sair"):
            from login.service import logout
            logout()

        if menu_options == 'Início':
            show_home()

        if menu_options == 'Gêneros':
            show_genres()

        if menu_options == 'Atores':
            show_actors()

        if menu_options == 'Filmes':
            show_movies()

        if menu_options == 'Avaliações':
            show_reviews()


if __name__ == "__main__":
    main()
