import streamlit as st
import pandas as pd
import numpy as np
import plotly.express as px
import plotly.graph_objects as go

st.set_page_config(
    page_title="Analytics & Segurança | Dashboard Executivo",
    page_icon="📊",
    layout="wide"
)

@st.cache_data
def carregar_dados():
    np.random.seed(42)
    datas = pd.date_range(start="2026-01-01", end="2026-12-01", freq="D")
    n = len(datas)

    regioes = ["Sul", "Sudeste", "Nordeste", "Centro-Oeste", "Norte"]
    categorias = ["Cloud & Infra", "Segurança", "Análise de Dados", "Suporte TI", "Licenças"]
    status_risco = ["Baixo", "Médio", "Alto", "Crítico"]

    df = pd.DataFrame({
        "Data": datas,
        "Mes": datas.strftime("%Y-%m"),
        "Regiao": np.random.choice(regioes, n, p=[0.3, 0.35, 0.15, 0.12, 0.08]),
        "Categoria": np.random.choice(categorias, n),
        "Receita": np.random.uniform(5000, 45000, n).round(2),
        "Custo": np.random.uniform(2000, 20000, n).round(2),
        "Incidentes_Bloqueados": np.random.poisson(lam=18, size=n),
        "Tempo_Resposta_Min": np.random.normal(loc=25, scale=8, size=n).clip(5, 90).round(1),
        "Nivel_Risco": np.random.choice(status_risco, n, p=[0.5, 0.3, 0.15, 0.05]),
        "Satisfacao_Cliente": np.random.uniform(3.5, 5.0, n).round(2)
    })
    df["Lucro"] = df["Receita"] - df["Custo"]
    return df

df = carregar_dados()

st.sidebar.header("🎛️ Filtros de Análise")
regioes_sel = st.sidebar.multiselect(
    "Selecione as Regiões:",
    options=df["Regiao"].unique(),
    default=df["Regiao"].unique()
)

categorias_sel = st.sidebar.multiselect(
    "Selecione as Categorias:",
    options=df["Categoria"].unique(),
    default=df["Categoria"].unique()
)

df_filtrado = df[(df["Regiao"].isin(regioes_sel)) & (df["Categoria"].isin(categorias_sel))]

st.title("📊 Painel Integrado de BI, Operações & Segurança")
st.markdown("Monitoramento multidimensional de receita, eficiência operacional e eventos de risco.")

col1, col2, col3, col4 = st.columns(4)
col1.metric("Receita Total", f"R$ {df_filtrado['Receita'].sum():,.2f}", "+12.4%")
col2.metric("Lucro Líquido", f"R$ {df_filtrado['Lucro'].sum():,.2f}", "+8.7%")
col3.metric("Ameaças Bloqueadas", f"{df_filtrado['Incidentes_Bloqueados'].sum():,}", "-4.2% risco")
col4.metric("SLA Médio (Min)", f"{df_filtrado['Tempo_Resposta_Min'].mean():.1f} min", "-2.1 min")

st.divider()

c1, c2 = st.columns([2, 1])

with c1:
    st.subheader("1. Evolução Mensal: Receita vs. Lucro (Área & Linha)")
    df_mensal = df_filtrado.groupby("Mes")[["Receita", "Lucro"]].sum().reset_index()
    fig_area = px.area(
        df_mensal, x="Mes", y=["Receita", "Lucro"],
        color_discrete_sequence=["#00CC96", "#636EFA"],
        markers=True
    )
    fig_area.update_layout(height=350, margin=dict(l=10, r=10, t=30, b=10))
    st.plotly_chart(fig_area, use_container_width=True)

with c2:
    st.subheader("2. Distribuição por Nível de Risco (Rosca)")
    fig_donut = px.pie(
        df_filtrado, names="Nivel_Risco", hole=0.55,
        color="Nivel_Risco",
        color_discrete_map={
            "Baixo": "#00CC96", "Médio": "#FECB52",
            "Alto": "#FFA15A", "Crítico": "#EF553B"
        }
    )
    fig_donut.update_layout(height=350, margin=dict(l=10, r=10, t=30, b=10))
    st.plotly_chart(fig_donut, use_container_width=True)

c3, c4 = st.columns(2)

with c3:
    st.subheader("3. Desempenho por Categoria e Região (Barras)")
    df_cat = df_filtrado.groupby(["Categoria", "Regiao"])["Receita"].sum().reset_index()
    fig_bar = px.bar(
        df_cat, x="Categoria", y="Receita", color="Regiao",
        barmode="group", text_auto=".2s"
    )
    fig_bar.update_layout(height=380, margin=dict(l=10, r=10, t=30, b=10))
    st.plotly_chart(fig_bar, use_container_width=True)

with c4:
    st.subheader("4. Correlação: Tempo de Resposta vs. Satisfação (Dispersão)")
    fig_scatter = px.scatter(
        df_filtrado.sample(min(150, len(df_filtrado))),
        x="Tempo_Resposta_Min", y="Satisfacao_Cliente",
        size="Incidentes_Bloqueados", color="Categoria",
        hover_data=["Regiao"]
    )
    fig_scatter.update_layout(height=380, margin=dict(l=10, r=10, t=30, b=10))
    st.plotly_chart(fig_scatter, use_container_width=True)

c5, c6 = st.columns(2)

with c5:
    st.subheader("5. Intensidade de Incidentes por Região e Categoria (Heatmap)")
    pivot_heat = df_filtrado.pivot_table(
        index="Regiao", columns="Categoria",
        values="Incidentes_Bloqueados", aggfunc="sum", fill_value=0
    )
    fig_heat = px.imshow(
        pivot_heat, text_auto=True, aspect="auto",
        color_continuous_scale="RdPu"
    )
    fig_heat.update_layout(height=360, margin=dict(l=10, r=10, t=30, b=10))
    st.plotly_chart(fig_heat, use_container_width=True)

with c6:
    st.subheader("6. Comparativo Multidimensional por Região (Radar)")
    df_radar = df_filtrado.groupby("Regiao")[["Receita", "Lucro", "Incidentes_Bloqueados"]].mean().reset_index()
    for col in ["Receita", "Lucro", "Incidentes_Bloqueados"]:
        df_radar[col] = (df_radar[col] / df_radar[col].max()) * 100

    fig_radar = go.Figure()
    for _, row in df_radar.iterrows():
        fig_radar.add_trace(go.Scatterpolar(
            r=[row["Receita"], row["Lucro"], row["Incidentes_Bloqueados"]],
            theta=["Receita Média", "Lucro Médio", "Bloqueios de Segurança"],
            fill="toself",
            name=row["Regiao"]
        ))
    fig_radar.update_layout(
        polar=dict(radialaxis=dict(visible=True, range=[0, 100])),
        height=360, margin=dict(l=65, r=40, t=35, b=20)
    )
    st.plotly_chart(fig_radar, use_container_width=True)
