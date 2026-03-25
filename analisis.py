import numpy as np

def calcular_cambio_salarial(df):
    """Retorna el promedio del cambio porcentual salarial."""
    return df['cambio_salarial_porcentaje'].mean()

def analizar_factor_remoto(df):
    """Compara métricas entre puestos con alta y baja viabilidad remota."""
    mediana_remoto = df['puntaje_viabilidad_remoto'].median()
    
    alta_viabilidad = df[df['puntaje_viabilidad_remoto'] >= mediana_remoto]
    baja_viabilidad = df[df['puntaje_viabilidad_remoto'] < mediana_remoto]
    
    resultados = {
        'salario_promedio_alta_viabilidad': alta_viabilidad['salario_posterior_usd'].mean(),
        'riesgo_ia_alta_viabilidad': alta_viabilidad['puntaje_reemplazo_ia'].mean(),
        'salario_promedio_baja_viabilidad': baja_viabilidad['salario_posterior_usd'].mean(),
        'riesgo_ia_baja_viabilidad': baja_viabilidad['puntaje_reemplazo_ia'].mean(),
    }
    return resultados

def percentiles_riesgo_automatizacion(df):
    """Calcula los percentiles 25, 50 y 75 usando NumPy."""
    valores = df['riesgo_automatizacion_porcentaje'].dropna()
    p25, p50, p75 = np.percentile(valores, [25, 50, 75])
    return {'25%': p25, '50%': p50, '75%': p75}

def agrupar_datos_graficos(df):
    """Prepara las agrupaciones necesarias para los gráficos."""
    salario_pais = df.groupby('pais')['salario_posterior_usd'].mean().sort_values(ascending=False)
    presion_roles = df.groupby('rol_trabajo')['presion_transicion_habilidades'].mean().sort_values(ascending=False)
    
    return salario_pais, presion_roles