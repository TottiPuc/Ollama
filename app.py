import streamlit as st
import ollama
import uuid
from pypdf import PdfReader
from PIL import Image

# --- 1. Configuración Global ---
st.set_page_config(page_title="Totti Bot", page_icon="🧠", layout="wide")

st.markdown("""
<style>
    .stChatMessage { padding: 1.5rem; border-radius: 10px; margin-bottom: 1rem; }
    .stButton>button { width: 100%; border-radius: 5px; }
</style>
""", unsafe_allow_html=True)


# --- 2. Funciones Lógicas (Backend) ---

def extract_text_from_pdf(pdf_file):
    """Extrae texto crudo de un archivo PDF cargado."""
    try:
        pdf_reader = PdfReader(pdf_file)
        text = ""
        for page in pdf_reader.pages:
            text += page.extract_text()
        return text
    except Exception as e:
        return f"Error leyendo PDF: {e}"


# Gestión de Estado
if "chats" not in st.session_state:
    default_id = str(uuid.uuid4())
    st.session_state.chats = {default_id: {"title": "Nueva Conversación", "messages": [], "context": None}}
    st.session_state.current_chat_id = default_id


def create_new_chat():
    new_id = str(uuid.uuid4())
    st.session_state.chats[new_id] = {"title": "Nueva Conversación", "messages": [], "context": None}
    st.session_state.current_chat_id = new_id


def delete_current_chat():
    del st.session_state.chats[st.session_state.current_chat_id]
    if not st.session_state.chats:
        create_new_chat()
    else:
        st.session_state.current_chat_id = list(st.session_state.chats.keys())[-1]


# --- 3. Barra Lateral (Inputs y Configuración) ---
with st.sidebar:
    st.title("TOTTI BOT")
    image = Image.open('images/tottibot.png')
    # Ajusta el ancho según necesites
    st.image(image, width=150)


    # Selector de Modelo
    try:
        models_info = ollama.list()
        # Ajuste de compatibilidad según versión de librería ollama
        model_names = [m.get('model') for m in models_info.get('models', [])]
        selected_model = st.selectbox("🤖 Seleccione el modelo:", model_names, index=0)
    except Exception:
        st.warning("⚠️ Ollama no conectado")
        selected_model = "llama3.2"

    st.markdown("---")

    # RAG: Subida de Documentos
    st.subheader("📄 Base de Conocimiento (RAG)")
    uploaded_file = st.file_uploader("Sube un PDF para analizar", type=["pdf"])

    # Procesamiento del PDF (Solo si se sube uno nuevo)
    current_chat_data = st.session_state.chats[st.session_state.current_chat_id]

    if uploaded_file:
        with st.spinner("Analizando documento..."):
            extracted_text = extract_text_from_pdf(uploaded_file)
            # Guardamos el contexto EN EL CHAT ACTUAL
            current_chat_data["context"] = extracted_text
            st.success("✅ Documento inyectado en memoria")

    st.markdown("---")

    # Gestión de Chats
    if st.button("➕ Nuevo Chat", type="primary"):
        create_new_chat()
        st.rerun()

    st.markdown("### 🗂️ Historial")
    chat_ids = list(st.session_state.chats.keys())[::-1]
    for c_id in chat_ids:
        c_data = st.session_state.chats[c_id]
        if st.button(f"💬 {c_data['title']}", key=c_id):
            st.session_state.current_chat_id = c_id
            st.rerun()

    if st.button("🗑️ Borrar Actual"):
        delete_current_chat()
        st.rerun()

# --- 4. Área Principal (Lógica de Chat) ---

# Referencia al chat activo
active_chat = st.session_state.chats[st.session_state.current_chat_id]

st.header(f"🧠 {active_chat['title']}")

# Aviso visual si hay contexto activo
if active_chat.get("context"):
    st.info(f"💡 Este chat tiene acceso al documento PDF cargado.")

# Renderizar historial
for msg in active_chat["messages"]:
    role = msg["role"]
    # Ocultamos el mensaje de sistema del historial visual para no ensuciar
    if role != "system":
        with st.chat_message(role):
            st.markdown(msg["content"])

# INPUT DEL USUARIO
if prompt := st.chat_input("Preguntale a Totti..."):

    # 1. Agregar mensaje del usuario a la memoria visual y lógica
    active_chat["messages"].append({"role": "user", "content": prompt})
    with st.chat_message("user"):
        st.markdown(prompt)

    # 2. Construcción del Payload para Ollama
    # Aquí hacemos la magia del RAG: Inyectamos el contexto si existe
    messages_payload = []

    if active_chat.get("context"):
        # Instrucción de sistema con el contenido del PDF
        system_prompt = (
            f"Eres un asistente experto. Usa la siguiente información del documento para responder: \n\n"
            f"{active_chat['context']}\n\n"
            f"Si la respuesta no está en el documento, usa tu conocimiento general."
        )
        messages_payload.append({"role": "system", "content": system_prompt})

    # Añadimos el historial de conversación (para que tenga memoria del hilo)
    messages_payload.extend(active_chat["messages"])

    # 3. Generación de Respuesta
    with st.chat_message("assistant"):
        message_placeholder = st.empty()
        full_response = ""

        try:
            stream = ollama.chat(
                model=selected_model,
                messages=messages_payload,  # Enviamos payload con contexto + historial
                stream=True
            )

            for chunk in stream:
                content = chunk['message']['content']
                full_response += content
                message_placeholder.markdown(full_response + "▌")

            message_placeholder.markdown(full_response)

            # Guardamos la respuesta en el historial
            active_chat["messages"].append({"role": "assistant", "content": full_response})

            # 4. FIX DEL TITULO (Ahora ocurre DESPUÉS de responder)
            # Si es el primer mensaje real (o segundo si contamos el system), actualizamos título
            # No hacemos rerun para no cortar el flujo, se actualizará en la próxima interacción visualmente
            if len(active_chat["messages"]) <= 2:
                new_title = prompt[:30] + "..." if len(prompt) > 30 else prompt
                active_chat["title"] = new_title

        except Exception as e:
            st.error(f"Error generando respuesta: {e}")