import streamlit as st
import random
import time

# Configuración de tu marca kAFI cOu
st.set_page_config(page_title="Ley de Géminis - Loto SV", page_icon="🎳")
st.title("🧬 Dashboard Predictivo: Ley de Géminis")

# Controles de la Ley de Géminis
st.sidebar.header("🕹️ Panel de Control")
presion = st.sidebar.slider("Presión Atmosférica (hPa)", 900, 1100, 1015)
inercia = st.sidebar.slider("Inercia de Secuencia (%)", 0, 100, 80)
lanzamientos = st.sidebar.number_input("Número de jugadas", 1, 10, 5)

def generar_jugada(p, i):
    bolas = list(range(1, 47))
    pesos = [1.5 if (n < 10 or n > 40) else 1.0 for n in bolas] if p > 1013 else [1.0]*46
    tiro = random.choices(bolas, weights=pesos, k=1)
    while len(tiro) < 5:
        if random.random() < (i / 100):
            sig = (tiro[-1] % 46) + 1
            if sig not in tiro: tiro.append(sig)
        nuevo = random.choices(bolas, weights=pesos, k=1)[0]
        if nuevo not in tiro: tiro.append(nuevo)
    return sorted(tiro)

if st.button("🎳 ¡LANZAR TÓMBOLA GÉMINIS!"):
    st.write("### 🎰 Pronóstico para el Super Premio:")
    for j in range(lanzamientos):
        time.sleep(0.3)
        resultado = generar_jugada(presion, inercia)
        st.success(f"Jugada #{j+1}:  **{resultado}**")
      
