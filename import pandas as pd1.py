import pandas as pd
import plotly.express as px

# 1. CREAZIONE DEI DATI DI ESEMPIO (Dummy Data)
# Questi dati simulano la distribuzione degli studenti incrociando
# Area Geografica, Corso di Studi, Livello di Studio e Sesso.

data = {
    'Area Geografica': [
        'Nord', 'Nord', 'Nord', 'Nord', 'Nord', 'Nord',
        'Sud', 'Sud', 'Sud', 'Sud', 'Sud', 'Sud',
        'Centro', 'Centro', 'Centro', 'Centro',
        'Isole', 'Isole'
    ],
    'Corso di Studi': [
        'Scienze Salute', 'Scienze Salute', 'Ingegneria', 'Ingegneria', 'Umanistiche', 'Umanistiche',
        'Scienze Salute', 'Scienze Salute', 'Ingegneria', 'Ingegneria', 'Umanistiche', 'Umanistiche',
        'Scienze Salute', 'Scienze Salute', 'Umanistiche', 'Umanistiche',
        'Scienze Salute', 'Scienze Salute'
    ],
    'Livello di Studio': [
        'Triennale', 'Magistrale', 'Triennale', 'Magistrale', 'Triennale', 'Magistrale',
        'Triennale', 'Magistrale', 'Triennale', 'Magistrale', 'Triennale', 'Magistrale',
        'Triennale', 'Magistrale', 'Triennale', 'Magistrale',
        'Triennale', 'Magistrale'
    ],
    'Sesso': [
        'F', 'F', 'M', 'M', 'F', 'F',
        'F', 'F', 'M', 'M', 'F', 'F',
        'F', 'F', 'F', 'F',
        'F', 'F'
    ],
    'Conteggio Studenti (N)': [
        350, 150, 100, 50, 80, 40,  # Nord
        400, 200, 120, 60, 90, 45,  # Sud (la categoria più numerosa in questo esempio)
        250, 100, 70, 30,  # Centro
        60, 30  # Isole
    ]
}

df = pd.DataFrame(data)

# 2. CREAZIONE DEL GRAFICO ALBERO MAPPA MULTILIVELLO
# Usiamo la gerarchia definita nell'ordine:
# Area Geografica -> Corso di Studi -> Livello di Studio

fig = px.treemap(
    df,
    # Definisce la gerarchia dei rettangoli. L'ordine è cruciale.
    path=['Area Geografica', 'Corso di Studi', 'Livello di Studio'],
    
    # Definisce il valore che determina l'area di ciascun rettangolo
    values='Conteggio Studenti (N)',
    
    # Utilizza il Sesso per colorare le celle finali
    color='Sesso',
    
    # Mappa i colori in base al Sesso (F=predominante, M=minoritario)
    color_discrete_map={'(?)':'lightgrey', 'F':"#FF69B4A0", 'M':"#1E8FFFA0"},
    
    # Aggiunge etichette personalizzate al mouse-over (tooltip)
    hover_data=['Sesso'],
    
    title='Distribuzione Demografica e Accademica del Campione (Treemap Gerarchico)',
)

# Impostazioni di Layout
fig.update_layout(
    margin = dict(t=50, l=25, r=25, b=25)
)

# 3. SALVATAGGIO DEL GRAFICO COME FILE HTML
fig.write_html("index.html")

print("Grafico Treemap salvato come index.html!")