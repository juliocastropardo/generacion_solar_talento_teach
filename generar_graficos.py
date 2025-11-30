"""
Script para generar gráficos del proyecto que coinciden exactamente con el notebook
"""

import pandas as pd
import numpy as np
import matplotlib.pyplot as plt
import seaborn as sns
from pathlib import Path
import warnings
warnings.filterwarnings('ignore')

# Configuración de estilo (igual que el notebook)
plt.style.use('seaborn-v0_8')
sns.set_palette("husl")

def cargar_datos():
    """Cargar y preparar los datos exactamente como en el notebook"""
    print("Cargando datos...")
    
    # Cargar datos
    gen_plant1 = pd.read_csv('data/Plant_1_Generation_Data.csv')
    gen_plant2 = pd.read_csv('data/Plant_2_Generation_Data.csv')
    weather_plant1 = pd.read_csv('data/Plant_1_Weather_Sensor_Data.csv')
    weather_plant2 = pd.read_csv('data/Plant_2_Weather_Sensor_Data.csv')
    
    print(f"Plant 1 Generation: {gen_plant1.shape}")
    print(f"Plant 2 Generation: {gen_plant2.shape}")
    print(f"Plant 1 Weather: {weather_plant1.shape}")
    print(f"Plant 2 Weather: {weather_plant2.shape}")
    
    # Convertir fechas
    gen_plant1['DATE_TIME'] = pd.to_datetime(gen_plant1['DATE_TIME'], format='%d-%m-%Y %H:%M', errors='coerce')
    gen_plant2['DATE_TIME'] = pd.to_datetime(gen_plant2['DATE_TIME'], format='%Y-%m-%d %H:%M:%S', errors='coerce')
    weather_plant1['DATE_TIME'] = pd.to_datetime(weather_plant1['DATE_TIME'], format='%Y-%m-%d %H:%M:%S', errors='coerce')
    weather_plant2['DATE_TIME'] = pd.to_datetime(weather_plant2['DATE_TIME'], format='%Y-%m-%d %H:%M:%S', errors='coerce')
    
    # Filtrar fechas válidas
    gen_plant1 = gen_plant1[gen_plant1['DATE_TIME'].notna()].copy()
    gen_plant2 = gen_plant2[gen_plant2['DATE_TIME'].notna()].copy()
    weather_plant1 = weather_plant1[weather_plant1['DATE_TIME'].notna()].copy()
    weather_plant2 = weather_plant2[weather_plant2['DATE_TIME'].notna()].copy()
    
    # Agregar datos
    gen_plant1_agg = gen_plant1.groupby(['DATE_TIME', 'PLANT_ID']).agg({
        'DC_POWER': 'mean',
        'AC_POWER': 'mean',
        'DAILY_YIELD': 'mean'
    }).reset_index()
    
    gen_plant2_agg = gen_plant2.groupby(['DATE_TIME', 'PLANT_ID']).agg({
        'DC_POWER': 'mean',
        'AC_POWER': 'mean',
        'DAILY_YIELD': 'mean'
    }).reset_index()
    
    weather_plant1_agg = weather_plant1.groupby(['DATE_TIME', 'PLANT_ID']).agg({
        'AMBIENT_TEMPERATURE': 'mean',
        'MODULE_TEMPERATURE': 'mean',
        'IRRADIATION': 'mean'
    }).reset_index()
    
    weather_plant2_agg = weather_plant2.groupby(['DATE_TIME', 'PLANT_ID']).agg({
        'AMBIENT_TEMPERATURE': 'mean',
        'MODULE_TEMPERATURE': 'mean',
        'IRRADIATION': 'mean'
    }).reset_index()
    
    # Combinar con left join
    df_plant1 = pd.merge(gen_plant1_agg, weather_plant1_agg, on=['DATE_TIME', 'PLANT_ID'], how='left')
    df_plant2 = pd.merge(gen_plant2_agg, weather_plant2_agg, on=['DATE_TIME', 'PLANT_ID'], how='left')
    
    # Rellenar valores faltantes
    for col in ['AMBIENT_TEMPERATURE', 'MODULE_TEMPERATURE', 'IRRADIATION']:
        df_plant1[col] = df_plant1[col].ffill().bfill()
        df_plant2[col] = df_plant2[col].ffill().bfill()
        df_plant1[col] = df_plant1[col].fillna(df_plant1[col].median())
        df_plant2[col] = df_plant2[col].fillna(df_plant2[col].median())
    
    df = pd.concat([df_plant1, df_plant2], ignore_index=True)
    
    # Crear variables como en el notebook
    df['hora_dia'] = df['DATE_TIME'].dt.hour
    df['dia_año'] = df['DATE_TIME'].dt.dayofyear
    df['mes'] = df['DATE_TIME'].dt.month
    df['dia_semana'] = df['DATE_TIME'].dt.dayofweek
    
    df['GHI'] = df['IRRADIATION'] * 1000
    df['DNI'] = df['GHI'] * 0.7
    df['DIF'] = df['GHI'] * 0.3
    
    df['temperatura_ambiente'] = df['AMBIENT_TEMPERATURE']
    df['temperatura_modulo'] = df['MODULE_TEMPERATURE']
    
    df['velocidad_viento'] = 5.0
    df['humedad_relativa'] = 60.0
    df['cobertura_nubosa'] = (1 - df['IRRADIATION'] / df['IRRADIATION'].max()) * 100
    df['tilt'] = 30.0
    df['azimuth'] = 180.0
    
    max_power_by_plant = df.groupby('PLANT_ID')['DC_POWER'].max()
    df['capacidad_instalada_kWp'] = df['PLANT_ID'].map(max_power_by_plant) / 1000
    
    df['eficiencia_sistema'] = (df['AC_POWER'] / df['DC_POWER']).fillna(0.18)
    df['energia_generada_kW'] = df['AC_POWER'] / 1000
    
    # Seleccionar columnas finales
    columnas_finales = [
        'GHI', 'DNI', 'DIF', 'temperatura_ambiente', 'velocidad_viento',
        'humedad_relativa', 'cobertura_nubosa', 'hora_dia', 'dia_año',
        'tilt', 'azimuth', 'capacidad_instalada_kWp', 'temperatura_modulo', 'eficiencia_sistema',
        'energia_generada_kW'
    ]
    
    df = df[columnas_finales]
    df = df[df['energia_generada_kW'].notna() & np.isfinite(df['energia_generada_kW'])]
    df = df[df['energia_generada_kW'] >= 0]
    
    return df

def generar_grafico_distribucion(df, output_dir='graficos'):
    """Gráfico de distribución - EXACTO al notebook"""
    Path(output_dir).mkdir(exist_ok=True)
    
    plt.figure(figsize=(12, 5))
    
    plt.subplot(1, 2, 1)
    plt.hist(df['energia_generada_kW'], bins=50, edgecolor='black')
    plt.title(f'Distribución de Energía Generada (kW)\nTotal de registros: {len(df):,}')
    plt.xlabel('Energía Generada (kW)')
    plt.ylabel('Frecuencia (número de mediciones de 15 min)')
    
    plt.subplot(1, 2, 2)
    plt.boxplot(df['energia_generada_kW'])
    plt.title('Boxplot de Energía Generada')
    plt.ylabel('Energía Generada (kW)')
    
    plt.tight_layout()
    plt.savefig(f'{output_dir}/distribucion_energia.png', dpi=300, bbox_inches='tight')
    plt.close()
    print(f"  Grafico de distribucion guardado")

def generar_grafico_correlacion(df, output_dir='graficos'):
    """Matriz de correlación - EXACTO al notebook"""
    Path(output_dir).mkdir(exist_ok=True)
    
    plt.figure(figsize=(14, 10))
    correlation_matrix = df.corr()
    sns.heatmap(correlation_matrix, annot=True, fmt='.2f', cmap='coolwarm', center=0,
                square=True, linewidths=1, cbar_kws={"shrink": 0.8})
    plt.title(f'Matriz de Correlación entre Variables\nTotal de registros: {len(df):,}')
    plt.tight_layout()
    plt.savefig(f'{output_dir}/matriz_correlacion.png', dpi=300, bbox_inches='tight')
    plt.close()
    print(f"  Matriz de correlacion guardada")

def generar_grafico_relaciones(df, output_dir='graficos'):
    """Gráficos de relaciones - EXACTO al notebook"""
    Path(output_dir).mkdir(exist_ok=True)
    
    fig, axes = plt.subplots(2, 3, figsize=(18, 10))
    
    variables_clave = ['GHI', 'temperatura_ambiente', 'velocidad_viento', 
                       'humedad_relativa', 'cobertura_nubosa', 'capacidad_instalada_kWp']
    
    for idx, var in enumerate(variables_clave):
        row = idx // 3
        col = idx % 3
        axes[row, col].scatter(df[var], df['energia_generada_kW'], alpha=0.5)
        axes[row, col].set_xlabel(var)
        axes[row, col].set_ylabel('Energía Generada (kW)')
        axes[row, col].set_title(f'{var} vs Energía Generada')
    
    plt.suptitle(f'Análisis de Relaciones - Total de registros: {len(df):,}', y=1.02, fontsize=14)
    plt.tight_layout()
    plt.savefig(f'{output_dir}/relaciones_variables.png', dpi=300, bbox_inches='tight')
    plt.close()
    print(f"  Grafico de relaciones guardado")

def generar_grafico_temporal(df, output_dir='graficos'):
    """Gráfico temporal - EXACTO al notebook"""
    Path(output_dir).mkdir(exist_ok=True)
    
    df_hora = df.groupby('hora_dia')['energia_generada_kW'].mean().reset_index()
    
    fig, ax = plt.subplots(figsize=(12, 6))
    ax.plot(df_hora['hora_dia'], df_hora['energia_generada_kW'], 
           marker='o', linewidth=2.5, markersize=8, color='#1E88E5', label='Energía Promedio')
    ax.fill_between(df_hora['hora_dia'], df_hora['energia_generada_kW'], 
                   alpha=0.3, color='#FFB300')
    ax.set_xlabel('Hora del Día', fontsize=12)
    ax.set_ylabel('Energía Generada Promedio (kW)', fontsize=12)
    ax.set_title('Energía Generada por Hora del Día', fontsize=14, fontweight='bold')
    ax.grid(True, alpha=0.3)
    ax.set_xticks(range(0, 24, 2))
    ax.legend()
    plt.tight_layout()
    plt.savefig(f'{output_dir}/energia_temporal.png', dpi=300, bbox_inches='tight')
    plt.close()
    print(f"  Grafico temporal guardado")

def generar_todos_los_graficos():
    """Generar todos los gráficos"""
    print("="*60)
    print("Generando graficos (iguales al notebook)...")
    print("="*60)
    
    try:
        df = cargar_datos()
        print(f"\nDatos cargados: {len(df):,} registros\n")
        
        generar_grafico_distribucion(df)
        generar_grafico_correlacion(df)
        generar_grafico_relaciones(df)
        generar_grafico_temporal(df)
        
        print("\n" + "="*60)
        print("Todos los graficos generados exitosamente!")
        print("="*60)
        
    except Exception as e:
        print(f"Error al generar graficos: {e}")
        import traceback
        traceback.print_exc()

if __name__ == "__main__":
    generar_todos_los_graficos()
