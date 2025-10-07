import streamlit as st
import requests

# URL base para la Dog API
DOG_API_BASE_URL = "https://dog.ceo/api/"

# --- Funciones para interactuar con la API ---

@st.cache_data(ttl=3600)  # Almacena en caché la lista de razas por 1 hora
def obtener_lista_de_razas():
    """
    Obtiene la lista de todas las razas de perro disponibles en la API.
    """
    url = f"{DOG_API_BASE_URL}breeds/list/all"
    try:
        response = requests.get(url)
        response.raise_for_status()
        data = response.json()
        
        razas = [raza.capitalize() for raza in data['message'].keys()]
        
        return sorted(razas) # Devuelve las razas ordenadas alfabéticamente
        
    except requests.exceptions.RequestException as e:
        st.error(f"Error al obtener la lista de razas: {e}")
        return []

def obtener_imagen_aleatoria_por_raza(raza):
    """
    Obtiene una imagen aleatoria para una raza de perro específica.
    """
    # La API espera el nombre en minúsculas
    raza_lower = raza.lower()
    url = f"{DOG_API_BASE_URL}breed/{raza_lower}/images/random"
    
    try:
        response = requests.get(url)
        response.raise_for_status()
        data = response.json()
        
        if data['status'] == 'success':
            return data['message'] # Esta es la URL de la imagen
        else:
            st.warning(f"No se pudo obtener una imagen para la raza {raza}.")
            return None
            
    except requests.exceptions.RequestException as e:
        st.error(f"Error al obtener la imagen: {e}")
        return None

st.set_page_config(
    page_title="Dog API Explorer",
    page_icon="🐶",
    layout="centered"
)

st.title("🐶 Explorador de Razas de Perros 🐕")
st.markdown("Selecciona una raza para ver una foto aleatoria.")

# 1. Cargar y mostrar el selector de razas
razas_disponibles = obtener_lista_de_razas()

if razas_disponibles:
    
    # Añadimos una opción por defecto
    razas_con_opcion = ["--- Selecciona una Raza ---"] + razas_disponibles
    
    raza_seleccionada = st.selectbox(
        "Raza:",
        razas_con_opcion
    )

    if raza_seleccionada != "--- Selecciona una Raza ---":
        
        st.markdown("---")
        
        # Botón para pedir la foto
        if st.button(f"Mostrar Imagen de {raza_seleccionada}", key="fetch_button"):
            
            with st.spinner(f"Buscando el mejor ejemplar de {raza_seleccionada}..."):
                
                # 3. Consumir la API y mostrar el resultado
                imagen_url = obtener_imagen_aleatoria_por_raza(raza_seleccionada)
                
                if imagen_url:
                    st.subheader(f"¡Un hermoso {raza_seleccionada}!")
                    # Muestra la imagen directamente desde la URL
                    # st.image(imagen_url, caption=f"Foto aleatoria de un {raza_seleccionada}", use_column_width=True)
                    st.image(imagen_url, caption=f"Foto aleatoria de un {raza_seleccionada}", use_container_width=True)
                # Opcional: Permitir al usuario obtener otra imagen de la misma raza
                st.button("Otra Imagen Aleatoria", key="refetch_button")
        
    else:
        st.info("Por favor, selecciona una raza del menú para comenzar.")

else:
    st.error("No se pudo cargar la lista de razas. Intenta recargar la aplicación.")