# -*- coding: utf-8 -*-
import streamlit as st
import json
from typing import List, Dict
import os

# Configuración de la página
st.set_page_config(
    page_title="Amazon Watches - Relojes de Hombres",
    page_icon="⌚",
    layout="wide"
)

def load_watches_data(filename: str = 'watches_data.json') -> List[Dict]:
    """Carga los datos de relojes desde el archivo JSON"""
    try:
        if os.path.exists(filename):
            with open(filename, 'r', encoding='utf-8') as f:
                return json.load(f)
        else:
            st.error(f"No se encontró el archivo {filename}. Ejecuta primero el scraper.")
            return []
    except Exception as e:
        st.error(f"Error al cargar datos: {str(e)}")
        return []

def display_watch_card(watch: Dict):
    """Muestra una tarjeta de reloj con su información"""
    with st.container():
        col_img, col_info, col_price = st.columns([1, 2, 1])

        # Columna de imagen
        with col_img:
            if watch.get('image'):
                st.image(watch['image'], use_column_width=True)
            else:
                st.markdown("_Sin imagen_")

        # Columna de información
        with col_info:
            st.markdown(f"### {watch['name']}")
            st.markdown(f"**Marca:** {watch['brand']}")
            if watch.get('rating'):
                st.markdown(f"⭐ {watch['rating']}")
            if watch.get('reviews_count'):
                st.markdown(f"📝 {watch['reviews_count']}")

        # Columna de precio y botón
        with col_price:
            st.markdown(f"## ${watch['price']:.2f}")
            if watch['url']:
                st.link_button("Ver en Amazon 🛒", watch['url'], use_container_width=True)

        st.markdown("---")

def main():
    # Título principal
    st.title("⌚ Amazon Watches - Relojes de Hombres")
    st.markdown("### Relojes de hombres menores a $100")

    # Cargar datos
    watches = load_watches_data()

    if not watches:
        st.warning("No hay datos disponibles. Ejecuta el scraper primero con: `py scraper.py`")
        st.stop()

    # Sidebar con filtros
    st.sidebar.header("Filtros")

    # Filtro por precio
    min_price, max_price = st.sidebar.slider(
        "Rango de precio ($)",
        min_value=0.0,
        max_value=100.0,
        value=(0.0, 100.0),
        step=5.0
    )

    # Filtro por marca
    all_brands = sorted(list(set([w['brand'] for w in watches if w['brand']])))
    selected_brands = st.sidebar.multiselect(
        "Filtrar por marca",
        options=all_brands,
        default=[]
    )

    # Búsqueda por texto
    search_term = st.sidebar.text_input("Buscar por nombre")

    # Ordenar por
    sort_option = st.sidebar.selectbox(
        "Ordenar por",
        ["Precio (menor a mayor)", "Precio (mayor a menor)", "Nombre (A-Z)", "Nombre (Z-A)"]
    )

    # Aplicar filtros
    filtered_watches = watches

    # Filtro por precio
    filtered_watches = [w for w in filtered_watches if min_price <= w['price'] <= max_price]

    # Filtro por marca
    if selected_brands:
        filtered_watches = [w for w in filtered_watches if w['brand'] in selected_brands]

    # Filtro por búsqueda
    if search_term:
        filtered_watches = [
            w for w in filtered_watches
            if search_term.lower() in w['name'].lower()
        ]

    # Ordenar
    if sort_option == "Precio (menor a mayor)":
        filtered_watches = sorted(filtered_watches, key=lambda x: x['price'])
    elif sort_option == "Precio (mayor a menor)":
        filtered_watches = sorted(filtered_watches, key=lambda x: x['price'], reverse=True)
    elif sort_option == "Nombre (A-Z)":
        filtered_watches = sorted(filtered_watches, key=lambda x: x['name'])
    elif sort_option == "Nombre (Z-A)":
        filtered_watches = sorted(filtered_watches, key=lambda x: x['name'], reverse=True)

    # Estadísticas
    st.sidebar.markdown("---")
    st.sidebar.markdown("### Estadísticas")
    st.sidebar.metric("Total de relojes", len(watches))
    st.sidebar.metric("Relojes filtrados", len(filtered_watches))
    if filtered_watches:
        avg_price = sum(w['price'] for w in filtered_watches) / len(filtered_watches)
        st.sidebar.metric("Precio promedio", f"${avg_price:.2f}")

    # Mostrar resultados
    st.markdown(f"#### Mostrando {len(filtered_watches)} resultados")

    if filtered_watches:
        # Opción de vista
        view_mode = st.radio("Modo de vista", ["Tarjetas", "Tabla"], horizontal=True)

        if view_mode == "Tarjetas":
            # Vista de tarjetas
            for watch in filtered_watches:
                display_watch_card(watch)
        else:
            # Vista de tabla con imágenes
            for watch in filtered_watches:
                col1, col2, col3, col4, col5, col6 = st.columns([1, 3, 1.5, 1, 1, 1])

                with col1:
                    if watch.get('image'):
                        st.image(watch['image'], width=80)
                    else:
                        st.write("---")

                with col2:
                    st.write(watch['name'][:60] + "..." if len(watch['name']) > 60 else watch['name'])

                with col3:
                    st.write(watch['brand'])

                with col4:
                    st.write(f"${watch['price']:.2f}")

                with col5:
                    if watch.get('rating'):
                        st.write(watch['rating'][:3])

                with col6:
                    if watch['url']:
                        st.link_button("🔗", watch['url'], key=f"btn_{filtered_watches.index(watch)}")

                st.markdown("---")

    else:
        st.info("No se encontraron relojes con los filtros aplicados.")

    # Footer
    st.markdown("---")
    st.markdown(
        """
        <div style='text-align: center'>
            <p>Datos obtenidos de Amazon mediante web scraping</p>
            <p>⌚ Amazon Watches Scraper - Desarrollado con Python y Streamlit</p>
        </div>
        """,
        unsafe_allow_html=True
    )


if __name__ == "__main__":
    main()
