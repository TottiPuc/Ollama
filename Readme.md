# 🏗️ Ollama RAG Pro: Local AI Station

[![Python](https://img.shields.io/badge/Python-3.13%2B-blue?style=for-the-badge&logo=python&logoColor=white)](https://www.python.org/)
[![Streamlit](https://img.shields.io/badge/Streamlit-1.51%2B-FF4B4B?style=for-the-badge&logo=streamlit&logoColor=white)](https://streamlit.io/)
[![Ollama](https://img.shields.io/badge/Ollama-Local%20LLM-black?style=for-the-badge&logo=ollama&logoColor=white)](https://ollama.com/)

> **Tu propio ChatGPT privado, gratuito y corriendo 100% en local.**

Este proyecto es una interfaz gráfica construida con **Streamlit** para interactuar con modelos LLM locales gestionados por **Ollama**. Incluye capacidades de **RAG (Retrieval-Augmented Generation)** para chatear con tus documentos PDF y gestión de múltiples sesiones.

---

##  Características Principales

* **🧠 100% Local y privado:** Tus datos nunca salen de tu ordenador. Cero costes de API.
* **📚 RAG Pragmático:** Sube archivos PDF e inyecta su contenido en el contexto del modelo instantáneamente.
* **💬 Gestión Multi-Sesión:** Crea, navega y borra diferentes hilos de conversación (con persistencia en memoria).
* **⚙️ Selector Dinámico:** La app detecta automáticamente qué modelos tienes instalados en Ollama.


## 🛠️ Prerrequisitos

Antes de empezar, asegúrate de tener instalado:

1.  **Python 3.13+**
2.  **Ollama:** Descárgalo en [ollama.com](https://ollama.com).

Una vez instalado Ollama, abre tu terminal y descarga un modelo base (recomendamos Llama 3.2):

```bash
ollama pull llama3.2
```

## 🚀 Instalación
Clona el repositorio:

```bash
git clone https://github.com/TottiPuc/Ollama.git
```
Crea y activa un entorno virtual:
```bash
conda create -n LLM python=3.13 -y
```

Instala las dependencias:

```bash
pip install -r requirements.txt
```

Ejecuta el archivo principal

```bash
streamlit run app.py
```

---

## 📸 Demo
![images/img.png](images/img.png)
---