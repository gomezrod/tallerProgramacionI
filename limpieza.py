import pandas as pd

def cargar_datos(ruta_archivo):
    """Carga el archivo CSV en un DataFrame."""
    return pd.read_csv(ruta_archivo)

def limpiar_dataset(df):
    """Realiza la limpieza integral del dataset (nulos, duplicados, casteos)."""
    # 1. Eliminar duplicados
    df = df.drop_duplicates().copy()
    
    # 2. Limpieza y casteo de salarios a numérico
    for col in ['salary_before_usd', 'salary_after_usd']:
        df[col] = df[col].astype(str).str.replace('$', '', regex=False).str.replace(',', '', regex=False)
        df[col] = pd.to_numeric(df[col], errors='coerce')
        
    # 3. Estandarizar columnas a minúsculas y sin espacios
    df.columns = df.columns.str.lower().str.replace(' ', '_').str.replace('.', '', regex=False)
    
    # 4. Traducir nombres de columnas
    column_translation_map = {
        'job_id': 'id_trabajo', 'job_role': 'rol_trabajo', 'industry': 'industria',
        'country': 'pais', 'year': 'anio', 'automation_risk_percent': 'riesgo_automatizacion_porcentaje',
        'skill_gap_index': 'indice_brecha_habilidad', 'salary_before_usd': 'salario_anterior_usd',
        'salary_after_usd': 'salario_posterior_usd', 'salary_change_percent': 'cambio_salarial_porcentaje',
        'skill_demand_growth_percent': 'crecimiento_demanda_habilidad_porcentaje',
        'remote_feasibility_score': 'puntaje_viabilidad_remoto', 'ai_adoption_level': 'nivel_adopcion_ia',
        'ai_replacement_score': 'puntaje_reemplazo_ia', 'education_requirement_level': 'nivel_educacion_requerido',
        'automation_risk_category': 'riesgo_automatizacion_categoria',
        'skill_transition_pressure': 'presion_transicion_habilidades',
        'wage_volatility_index': 'indice_volatilidad_salarial',
        'reskilling_urgency_score': 'urgencia_recapacitacion_habilidades',
        'ai_disruption_intensity': 'intensidad_disrupcion_ia'
    }
    df = df.rename(columns=column_translation_map)
    
    # 5. Limpieza y estandarización de categorías
    df['industria'] = df['industria'].astype(str).str.lower().str.strip()
    df['industria'] = df['industria'].replace({
        'finance': 'financiero', 'it': 'tecnologia', 'technology': 'tecnologia',
        'manufacturing': 'manufactura', 'retail': 'comercio_minorista', 'nan': 'NaN'
    })
    
    df['nivel_educacion_requerido'] = df['nivel_educacion_requerido'].map({
        1: 'secundario', 2: 'tecnico', 3: 'grado', 4: 'maestria', 5: 'doctorado'
    })
    
    df['riesgo_automatizacion_categoria'] = df['riesgo_automatizacion_categoria'].map({
        'Low': 'Bajo', 'Medium': 'Medio', 'High': 'Alto'
    })
    
    return df

def filtrar_por_industria(df, industria="comercio_minorista"):
    """Filtra el dataset para retornar solo una industria específica."""
    return df[df['industria'] == industria].copy()