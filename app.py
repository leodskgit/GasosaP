import streamlit as st

# Configuração da página para parecer um App de celular
st.set_page_config(page_title="Calculadora Híbrida", page_icon="⚡")

# 1. Dados Simulados (Fipe + Inmetro)
veiculos = {
    "BYD": {
        "Song Plus 2024": {"gas": 14.9, "elet": 5.3},
        "King Sedan 2024": {"gas": 16.3, "elet": 5.5},
        "Dolphin Plus 2024": {"gas": 999, "elet": 6.2} # Exemplo 100% elétrico
    },
    "GWM": {
        "Haval H6 PHEV 2024": {"gas": 11.7, "elet": 5.0},
        "Ora 03 Skin 2024": {"gas": 999, "elet": 5.8}
    },
    "Volvo": {
        "XC60 Recharge 2024": {"gas": 11.1, "elet": 4.5}
    }
}

# --- INTERFACE ---
st.title("🚗 Gasolina ou Elétrico?")
st.subheader("Descubra qual compensa mais agora")

# Colunas para os seletores de veículo
marca = st.selectbox("Selecione o Fabricante", list(veiculos.keys()))
modelo = st.selectbox("Selecione o Modelo/Versão", list(veiculos[marca].keys()))

st.divider()

# Inputs de preço com visual de "Card"
col1, col2 = st.columns(2)
with col1:
    preco_gas = st.number_input("Gasolina (R$/L)", min_value=0.1, value=5.80, step=0.10)
with col2:
    preco_kwh = st.number_input("Energia (R$/kWh)", min_value=0.1, value=0.90, step=0.05)

# --- LÓGICA ---
dados = veiculos[marca][modelo]
c_gas = dados["gas"]
c_elet = dados["elet"]

cpk_gas = preco_gas / c_gas
cpk_elet = preco_kwh / c_elet

st.divider()

# --- RESULTADO ---
if cpk_elet < cpk_gas:
    st.success(f"✅ **Vantagem: ENERGIA ELÉTRICA**")
    teto = (preco_gas * c_elet) / c_gas
    st.metric("Custo por km (Elet)", f"R$ {cpk_elet:.2f}", delta=f"R$ {cpk_gas - cpk_elet:.2f} mais barato", delta_color="normal")
    st.info(f"💡 A energia compensa até **R$ {teto:.2f}/kWh** com a gasolina a esse preço.")
else:
    st.warning(f"✅ **Vantagem: GASOLINA**")
    teto = (preco_kwh * c_gas) / c_elet
    st.metric("Custo por km (Gas)", f"R$ {cpk_gas:.2f}", delta=f"R$ {cpk_elet - cpk_gas:.2f} mais barato", delta_color="normal")
    st.info(f"💡 A gasolina compensa até **R$ {teto:.2f}/L** com a energia a esse preço.")
