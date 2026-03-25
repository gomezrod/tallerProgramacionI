import limpieza
import analisis
import graficos

def main():
    # 1. Cargar Datos
    print("Cargando datos...")
    df_crudo = limpieza.cargar_datos('ai_job_replacement_dirty.csv')
    
    # 2. Limpieza
    print("Limpiando dataset...")
    df_limpio = limpieza.limpiar_dataset(df_crudo)
    df_retail = limpieza.filtrar_por_industria(df_limpio, "comercio_minorista")
    
    with open('dataset_limpio.csv', 'w', encoding='utf-8') as f:
        df_limpio.to_csv(f, index=False)

    # 3. Análisis
    print("\n--- Resultados del Análisis (Retail) ---")
    promedio_cambio = analisis.calcular_cambio_salarial(df_retail)
    print(f"Promedio Cambio Salarial: {promedio_cambio:.2f}%")
    
    percentiles = analisis.percentiles_riesgo_automatizacion(df_retail)
    print(f"Percentiles de Riesgo de Automatización: {percentiles}")
    
    factor_remoto = analisis.analizar_factor_remoto(df_retail)
    print("Análisis Factor Remoto:")
    for llave, valor in factor_remoto.items():
        print(f" - {llave}: {valor:.2f}")

    # 4. Preparar variables para Gráficos
    salario_pais, presion_roles = analisis.agrupar_datos_graficos(df_retail)
    
    # 5. Graficar
    print("\nGenerando gráficos...")
    graficos.configurar_estilo()
    graficos.graficar_salario_por_pais(salario_pais)
    graficos.graficar_dispersion(df_retail)
    graficos.graficar_presion_habilidades(presion_roles)

if __name__ == "__main__":
    main()