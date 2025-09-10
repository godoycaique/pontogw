import streamlit as st
import pandas as pd
from datetime import datetime
from db import save_attendance, get_usuarios, validar_usuario, create_connection

st.set_page_config(page_title="Registro de Ponto", layout="centered")
st.title("Registro de Ponto Simples")

# Busca usuários cadastrados
usuarios = get_usuarios()

if not usuarios:
    st.warning("Nenhum usuário cadastrado. Cadastre usuários na tabela 'usuarios' do banco de dados.")
    st.stop()

# Seleção de usuário e senha
usuario = st.selectbox("Usuário", usuarios)
senha = st.text_input("Senha", type="password")
tipo = st.radio("Tipo de marcação", ["entrada", "saida"])

def ultimo_registro_do_dia(usuario):
    conn = create_connection()
    cursor = conn.cursor()
    cursor.execute("""
        SELECT tipo FROM ponto
        WHERE usuario = %s AND DATE(horario) = CURRENT_DATE
        ORDER BY horario DESC LIMIT 1
    """, (usuario,))
    row = cursor.fetchone()
    cursor.close()
    conn.close()
    return row[0] if row else None

def registros_do_dia(usuario):
    conn = create_connection()
    cursor = conn.cursor()
    cursor.execute("""
        SELECT tipo FROM ponto
        WHERE usuario = %s AND DATE(horario) = CURRENT_DATE
        ORDER BY horario
    """, (usuario,))
    rows = cursor.fetchall()
    cursor.close()
    conn.close()
    return [r[0] for r in rows]

if st.button("Registrar"):
    if not senha:
        st.error("Digite a senha.")
    elif not validar_usuario(usuario, senha):
        st.error("Usuário ou senha inválidos.")
    else:
        registros_hoje = registros_do_dia(usuario)
        ultimo_tipo = registros_hoje[-1] if registros_hoje else None

        if not registros_hoje:
            if tipo != "entrada":
                st.error("O primeiro registro do dia deve ser 'entrada'.")
            else:
                save_attendance(usuario, datetime.now(), tipo)
                st.success(f"{tipo.capitalize()} registrada para {usuario} em {datetime.now().strftime('%d/%m/%Y %H:%M:%S')}")
        else:
            if ultimo_tipo == tipo:
                st.error(f"Não é permitido registrar duas marcações de '{tipo}' seguidas no mesmo dia.")
            elif ultimo_tipo == "entrada" and tipo != "saida":
                st.error("Após uma 'entrada', o próximo registro deve ser 'saida'.")
            elif ultimo_tipo == "saida" and tipo != "entrada":
                st.error("Após uma 'saida', o próximo registro deve ser 'entrada'.")
            else:
                save_attendance(usuario, datetime.now(), tipo)
                st.success(f"{tipo.capitalize()} registrada para {usuario} em {datetime.now().strftime('%d/%m/%Y %H:%M:%S')}")

# Exibe registros do usuário selecionado
st.subheader("Registros de Ponto")

def carregar_registros(usuario, mes=None):
    conn = create_connection()
    cursor = conn.cursor()
    query = """
        SELECT 
            DATE(horario) as dia,
            MIN(CASE WHEN tipo = 'entrada' THEN horario END) as entrada,
            MAX(CASE WHEN tipo = 'saida' THEN horario END) as saida
        FROM ponto
        WHERE usuario = %s
    """
    params = [usuario]
    if mes:
        query += " AND DATE_TRUNC('month', horario) = DATE_TRUNC('month', %s::date)"
        params.append(mes)
    query += " GROUP BY DATE(horario) ORDER BY dia DESC"
    cursor.execute(query, params)
    rows = cursor.fetchall()
    cursor.close()
    conn.close()
    return rows

# Seleção de mês
meses = pd.date_range(end=datetime.now(), periods=12, freq='M').strftime('%Y-%m').tolist()
mes_selecionado = st.selectbox("Selecione o mês", meses, index=0)
mes_ref = f"{mes_selecionado}-01"

registros = carregar_registros(usuario, mes_ref)

if registros:
    df = pd.DataFrame(registros, columns=["Dia", "Entrada", "Saída"])
    # Calcula total de horas por dia
    df["Total Horas"] = (pd.to_datetime(df["Saída"]) - pd.to_datetime(df["Entrada"])).dt.total_seconds() / 3600
    df["Total Horas"] = df["Total Horas"].fillna(0).map(lambda x: f"{x:.2f}")
    st.dataframe(df)
    total_mes = df["Total Horas"].astype(float).sum()
    st.markdown(f"**Total de horas no mês:** {total_mes:.2f} h")
else:
    st.info("Nenhum registro encontrado para este mês.")