# 📊 Painel Integrado de BI, Operações & Segurança

Aplicação interativa desenvolvida em **Python** com **Streamlit** e **Plotly** para monitorização multidimensional de indicadores de negócio, eficiência operacional e eventos de segurança.

🔗 **Aplicação ao vivo:** [Analytics & Segurança | Dashboard Executivo](https://dashboard-executivo-bi-qqekjehzqwcsppxo77m4fa.streamlit.app/)

## ✨ Funcionalidades e Visualizações

* **Filtros interativos na barra lateral:** filtragem dinâmica por região (`Sul`, `Sudeste`, `Nordeste`, `Centro-Oeste`, `Norte`) e categoria (`Cloud & Infra`, `Segurança`, `Análise de Dados`, `Suporte TI`, `Licenças`).
* **Cartões de KPIs:** acompanhamento de *Receita Total*, *Lucro Líquido*, *Ameaças Bloqueadas* e *SLA Médio*.
* **6 gráficos interativos:**
  1. **Evolução Mensal (Área & Linha):** comparação temporal entre receita e lucro.
  2. **Distribuição por Nível de Risco (Rosca):** proporção de ocorrências entre *Baixo*, *Médio*, *Alto* e *Crítico*.
  3. **Desempenho por Categoria e Região (Barras Agrupadas):** análise comparativa de receita entre regiões e áreas.
  4. **Correlação Tempo de Resposta vs. Satisfação (Dispersão):** relação entre tempo de atendimento, satisfação do cliente e volume de incidentes bloqueados.
  5. **Intensidade de Incidentes (Heatmap):** mapa de calor cruzando regiões e categorias.
  6. **Comparativo Multidimensional (Radar):** visão normalizada por região em receita média, lucro médio e bloqueios de segurança.

## 🛠️ Tecnologias Utilizadas

* [Python](https://www.python.org/)
* [Streamlit](https://streamlit.io/)
* [Pandas](https://pandas.pydata.org/) & [NumPy](https://numpy.org/)
* [Plotly](https://plotly.com/python/)

## 🚀 Como Executar Localmente

```bash
pip install -r requirements.txt
streamlit run app.py
