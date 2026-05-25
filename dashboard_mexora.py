import pandas as pd
import plotly.graph_objects as go
from plotly.subplots import make_subplots
import os


df = pd.read_csv("silver cleaned/offres_nettoyees.csv")

# ── Palette ────────────────────────────────────────────────────────────────
BLUES  = ['#185FA5', '#378ADD', '#85B7EB', '#B5D4F4']
TEALS  = ['#0F6E56', '#1D9E75', '#5DCAA5', '#9FE1CB']
BG     = '#F8F7F4'
CARD   = '#FFFFFF'
TEXT   = '#2C2C2A'
MUTED  = '#888780'
GRID   = 'rgba(0,0,0,0.06)'

font = dict(family='Arial, sans-serif', color=TEXT)

# ── Données ────────────────────────────────────────────────────────────────
ville_counts = df['ville'].value_counts()

df_sal = df[df['salaire_clean'].notna()]
villes_sal = df_sal['ville'].value_counts().index.tolist()

contract_counts = df['type_contrat'].value_counts()

competences = ['Power BI', 'Spark', 'Laravel', 'Machine Learning', 'Python', 'SQL']
counts_skills = [
    df['description'].str.contains(c, case=False, na=False).sum()
    for c in competences
]
skill_colors = [
    BLUES[0] if c >= 40 else BLUES[1] if c >= 10 else BLUES[2] if c >= 5 else BLUES[3]
    for c in counts_skills
]

# ── Layout ─────────────────────────────────────────────────────────────────
fig = make_subplots(
    rows=2, cols=2,
    subplot_titles=[
        'Top des villes', 'Salaires par ville',
        'Types de contrats', 'Compétences clés'
    ],
    specs=[
        [{'type': 'xy'},    {'type': 'xy'}],
        [{'type': 'domain'}, {'type': 'xy'}],
    ],
    vertical_spacing=0.18,
    horizontal_spacing=0.10,
)

# ── 1. Top des villes ──────────────────────────────────────────────────────
fig.add_trace(go.Bar(
    x=ville_counts.index.tolist(),
    y=ville_counts.values.tolist(),
    marker_color=BLUES[:len(ville_counts)],
    text=ville_counts.values.tolist(),
    textposition='outside',
    textfont=dict(size=12, color=TEXT, family='Arial'),
    cliponaxis=False,
    showlegend=False,
    hovertemplate='<b>%{x}</b><br>%{y} offres<extra></extra>',
), row=1, col=1)

# ── 2. Salaires — box plots propres ───────────────────────────────────────
for i, ville in enumerate(villes_sal):
    vals = df_sal[df_sal['ville'] == ville]['salaire_clean'].dropna().tolist()
    fig.add_trace(go.Box(
        y=vals,
        name=ville,
        marker_color=BLUES[i % len(BLUES)],
        line_color=BLUES[i % len(BLUES)],
        fillcolor=BLUES[i % len(BLUES)],
        opacity=0.85,
        boxmean=False,
        showlegend=False,
        hovertemplate=(
            '<b>' + ville + '</b><br>'
            'Max : %{upperfence:,}<br>'
            'Q3 : %{q3:,}<br>'
            'Médiane : %{median:,}<br>'
            'Q1 : %{q1:,}<br>'
            'Min : %{lowerfence:,}<extra></extra>'
        ),
    ), row=1, col=2)

# ── 3. Donut contrats ──────────────────────────────────────────────────────
fig.add_trace(go.Pie(
    labels=contract_counts.index.tolist(),
    values=contract_counts.values.tolist(),
    hole=0.55,
    marker_colors=TEALS[:len(contract_counts)],
    textinfo='percent',
    textfont=dict(size=12, color='white', family='Arial'),
    insidetextorientation='radial',
    showlegend=True,
    legendgroup='contrats',
    hovertemplate='<b>%{label}</b><br>%{value} offres (%{percent})<extra></extra>',
), row=2, col=1)

# ── 4. Compétences horizontales ────────────────────────────────────────────
fig.add_trace(go.Bar(
    x=counts_skills,
    y=competences,
    orientation='h',
    marker_color=skill_colors,
    text=counts_skills,
    textposition='outside',
    textfont=dict(size=12, color=TEXT, family='Arial'),
    cliponaxis=False,
    showlegend=False,
    hovertemplate='<b>%{y}</b><br>%{x} offres<extra></extra>',
), row=2, col=2)

# ── Style global ───────────────────────────────────────────────────────────
fig.update_layout(
    title=dict(
        text='<b>Analyse du Marché IT — Recrutement Mexora</b>',
        font=dict(size=20, color=TEXT, family='Arial'),
        x=0.01, xanchor='left',
        y=0.99, yanchor='top',
    ),
    paper_bgcolor=BG,
    plot_bgcolor=CARD,
    font=font,
    height=820,
    width=1300,
    margin=dict(t=80, b=40, l=40, r=40),
    legend=dict(
        orientation='h',
        x=0.13, y=0.05,
        font=dict(size=11, color=MUTED),
        bgcolor='rgba(0,0,0,0)',
        borderwidth=0,
    ),
)

# Sous-titres des subplot_titles — repositionnés et stylisés
for ann in fig.layout.annotations:
    ann.update(
        font=dict(size=13, color=TEXT, family='Arial', weight='bold' if hasattr(ann.font, 'weight') else None),
        x=ann.x,
        xanchor='center',
    )

# Axes Top des villes
fig.update_xaxes(
    showgrid=False, zeroline=False,
    tickfont=dict(size=11, color=MUTED),
    row=1, col=1,
)
fig.update_yaxes(
    showgrid=True, gridcolor=GRID, gridwidth=1,
    zeroline=False, showline=False,
    tickfont=dict(size=11, color=MUTED),
    row=1, col=1,
)

# Axes Salaires
fig.update_xaxes(
    showgrid=False, zeroline=False,
    tickfont=dict(size=11, color=MUTED),
    row=1, col=2,
)
fig.update_yaxes(
    showgrid=True, gridcolor=GRID, gridwidth=1,
    zeroline=False, showline=False,
    tickfont=dict(size=11, color=MUTED),
    tickformat=',.0f',
    row=1, col=2,
)

# Axes Compétences
fig.update_xaxes(
    showgrid=True, gridcolor=GRID, gridwidth=1,
    zeroline=False, showline=False,
    tickfont=dict(size=11, color=MUTED),
    range=[0, max(counts_skills) * 1.18],
    row=2, col=2,
)
fig.update_yaxes(
    showgrid=False, zeroline=False,
    tickfont=dict(size=11, color=MUTED),
    row=2, col=2,
)

# Fond blanc sur chaque subplot xy
for r, c in [(1,1),(1,2),(2,2)]:
    fig.update_xaxes(row=r, col=c)
    fig.update_yaxes(row=r, col=c)

fig.update_traces(
    selector=dict(type='bar'),
    marker_line_width=0,
)

# ── Export ─────────────────────────────────────────────────────────────────
os.makedirs("Gold_Analysis", exist_ok=True)

# HTML interactif
fig.write_html("Gold_Analysis/dashboard_final.html")
print("✅ HTML interactif → Gold_Analysis/dashboard_final.html")

# PNG haute résolution
try:
    fig.write_image("Gold_Analysis/dashboard_final.png", scale=2)
    print("✅ PNG → Gold_Analysis/dashboard_final.png")
except Exception as e:
    print(f"⚠️  PNG non généré (kaleido manquant ?) : {e}")

fig.show()
