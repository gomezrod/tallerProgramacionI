import matplotlib.pyplot as plt
import seaborn as sns

def configurar_estilo():
    """Aplica una configuración global a los gráficos."""
    sns.set_theme(style="whitegrid")

def graficar_salario_por_pais(salario_pais):
    plt.figure(figsize=(10, 6))
    sns.barplot(
        x=salario_pais.index, y=salario_pais.values, 
        hue=salario_pais.index, palette='viridis', legend=False, edgecolor='black'
    )
    plt.title('Salario Promedio Post-IA en Retail por País', fontsize=14, fontweight='bold')
    plt.xlabel('País', fontsize=12)
    plt.ylabel('Salario Promedio (USD)', fontsize=12)
    plt.xticks(rotation=45)
    plt.tight_layout()
    plt.show()

def graficar_dispersion(df):
    plt.figure(figsize=(10, 6))
    plt.scatter(
        df['intensidad_disrupcion_ia'], df['cambio_salarial_porcentaje'], 
        color='royalblue', alpha=0.6, edgecolors='w', linewidth=0.5
    )
    plt.title('Impacto de la Intensidad de Disrupción de IA en el Cambio Salarial', fontsize=14, fontweight='bold')
    plt.xlabel('Intensidad de Disrupción de IA', fontsize=12)
    plt.ylabel('Cambio Salarial Porcentual', fontsize=12)
    plt.tight_layout()
    plt.show()

def graficar_presion_habilidades(presion_roles):
    plt.figure(figsize=(12, 7))
    sns.barplot(
        x=presion_roles.index, y=presion_roles.values, 
        hue=presion_roles.index, palette='plasma', legend=False, edgecolor='black'
    )
    plt.title('Roles con Mayor Presión de Transición de Habilidades', fontsize=14, fontweight='bold')
    plt.xlabel('Rol de Trabajo', fontsize=12)
    plt.ylabel('Presión Promedio', fontsize=12)
    plt.xticks(rotation=45, ha='right')
    plt.tight_layout()
    plt.show()