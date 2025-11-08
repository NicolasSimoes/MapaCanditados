import pandas as pd
import folium
from folium.plugins import MarkerCluster

# Carregar dados
df = pd.read_csv('nookk_com_bairros_coordenadas.csv', delimiter=';', encoding='latin-1')

# Limpar dados
df = df.dropna(subset=['latitude', 'longitude'])
df['latitude'] = pd.to_numeric(df['latitude'], errors='coerce')
df['longitude'] = pd.to_numeric(df['longitude'], errors='coerce')
df = df.dropna(subset=['latitude', 'longitude'])

# Calcular centro do mapa
centro_lat = df['latitude'].mean()
centro_lon = df['longitude'].mean()

# Criar mapa
mapa = folium.Map(
    location=[centro_lat, centro_lon],
    zoom_start=12,
    tiles='OpenStreetMap'
)

# Criar clusters para cada candidato
cluster_bella = MarkerCluster(
    name='BELLA CARMELO',
    overlay=True,
    control=True,
    icon_create_function='''
        function(cluster) {
            return L.divIcon({
                html: '<div style="background-color: #FFC0CB"><span>' + cluster.getChildCount() + '</span></div>',
                className: 'marker-cluster marker-cluster-small',
                iconSize: L.point(40, 40)
            });
        }
    '''
)

cluster_outros = MarkerCluster(
    name='CARMELO NETO',
    overlay=True,
    control=True,
    icon_create_function='''
        function(cluster) {
            return L.divIcon({
                html: '<div style="background-color: #ADD8E6"><span>' + cluster.getChildCount() + '</span></div>',
                className: 'marker-cluster marker-cluster-small',
                iconSize: L.point(40, 40)
            });
        }
    '''
)

# Adicionar marcadores
for idx, row in df.iterrows():
    popup_html = f"""
        <div style="width:200px">
            <b>Nome:</b> {row['nome']}<br>
            <b>Bairro:</b> {row['bairro_google']}<br>
            <b>Candidato:</b> {row['Canditado']}<br>
            <b>Endereço:</b> {row['endereco']}<br>
            <b>Gênero:</b> {row['genero']}
        </div>
    """
    
    # Criar marcador
    marker = folium.Marker(
        location=[row['latitude'], row['longitude']],
        popup=folium.Popup(popup_html, max_width=300),
        tooltip=f"{row['nome']} - {row['bairro_google']}",
        icon=folium.Icon(
            color='pink' if row['Canditado'] == 'BELLA CARMELO' else 'blue',
            icon='info-sign'
        )
    )
    
    # Adicionar ao cluster correto
    if row['Canditado'] == 'BELLA CARMELO':
        marker.add_to(cluster_bella)
    else:
        marker.add_to(cluster_outros)

# Adicionar clusters ao mapa
cluster_bella.add_to(mapa)
cluster_outros.add_to(mapa)

# Adicionar controle de camadas
folium.LayerControl().add_to(mapa)

# Salvar mapa
mapa.save('mapa_candidatos.html')
print('✅ Mapa salvo como mapa_candidatos.html')
print(f'📊 Total de registros processados: {len(df)}')
print(f'🎀 Registros BELLA CARMELO: {len(df[df["Canditado"] == "BELLA CARMELO"])}')
print(f'🔵 Registros outros candidatos: {len(df[df["Canditado"] != "BELLA CARMELO"])}')