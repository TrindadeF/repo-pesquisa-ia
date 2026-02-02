# Análise Descritiva - Percepção Social sobre IA

**Pesquisa:** Percepção Social sobre o Uso da Inteligência Artificial  
**Notebook:** 02 - Análise Descritiva  
**Autor:** [Nome]  
**Data:** [Data]

---

## Configuração Inicial

```python
# Importar bibliotecas
import pandas as pd
import numpy as np
import matplotlib.pyplot as plt
import seaborn as sns
from scipy import stats
import warnings
warnings.filterwarnings('ignore')

# Configurações de visualização
plt.style.use('seaborn-v0_8-darkgrid')
sns.set_palette("husl")
%matplotlib inline

# Configurações do pandas
pd.set_option('display.max_columns', None)
pd.set_option('display.float_format', '{:.2f}'.format)

print("✓ Bibliotecas carregadas com sucesso!")
```

---

## 1. Carregar Dados

```python
# Carregar dados tratados
df = pd.read_csv('../dados/tratados/dados_limpos.csv')

print(f"Dimensões do dataset: {df.shape}")
print(f"Número de participantes: {len(df)}")
print(f"Número de variáveis: {len(df.columns)}")

# Primeiras linhas
df.head()
```

---

## 2. Estatísticas Descritivas Gerais

### 2.1 Perfil Sociodemográfico

```python
# Distribuição por faixa etária
print("DISTRIBUIÇÃO POR FAIXA ETÁRIA")
print("="*50)
faixa_etaria_dist = df['faixa_etaria'].value_counts().sort_index()
print(faixa_etaria_dist)
print(f"\nPercentual:")
print((faixa_etaria_dist / len(df) * 100).round(2))
```

```python
# Visualização: Faixa Etária
plt.figure(figsize=(10, 6))
faixa_etaria_dist.plot(kind='bar', color='steelblue')
plt.title('Distribuição por Faixa Etária', fontsize=14, fontweight='bold')
plt.xlabel('Faixa Etária', fontsize=12)
plt.ylabel('Frequência', fontsize=12)
plt.xticks(rotation=45)
plt.tight_layout()
plt.savefig('../figuras/descritivas/distribuicao_faixa_etaria.png', dpi=300)
plt.show()
```

```python
# Distribuição por gênero
print("\nDISTRIBUIÇÃO POR GÊNERO")
print("="*50)
genero_dist = df['genero'].value_counts()
print(genero_dist)
print(f"\nPercentual:")
print((genero_dist / len(df) * 100).round(2))
```

```python
# Distribuição por região
print("\nDISTRIBUIÇÃO POR REGIÃO")
print("="*50)
regiao_dist = df['regiao'].value_counts()
print(regiao_dist)

# Visualização
plt.figure(figsize=(10, 6))
regiao_dist.plot(kind='barh', color='coral')
plt.title('Distribuição por Região', fontsize=14, fontweight='bold')
plt.xlabel('Frequência', fontsize=12)
plt.ylabel('Região', fontsize=12)
plt.tight_layout()
plt.savefig('../figuras/descritivas/distribuicao_regiao.png', dpi=300)
plt.show()
```

---

## 3. Análise de Uso de IA

### 3.1 Frequência de Uso por Tecnologia

```python
# Selecionar colunas de uso
colunas_uso = [col for col in df.columns if col.startswith('uso_')]

# Estatísticas descritivas
uso_stats = df[colunas_uso].describe()
print("ESTATÍSTICAS DE USO DE TECNOLOGIAS DE IA")
print("="*70)
print(uso_stats)
```

```python
# Média de uso por tecnologia
uso_medias = df[colunas_uso].mean().sort_values(ascending=False)

# Visualização
plt.figure(figsize=(12, 6))
uso_medias.plot(kind='bar', color='teal')
plt.title('Frequência Média de Uso por Tecnologia de IA', fontsize=14, fontweight='bold')
plt.xlabel('Tecnologia', fontsize=12)
plt.ylabel('Média (1=Nunca, 5=Diariamente)', fontsize=12)
plt.xticks(rotation=45, ha='right')
plt.axhline(y=3, color='red', linestyle='--', alpha=0.5, label='Uso Ocasional')
plt.legend()
plt.tight_layout()
plt.savefig('../figuras/descritivas/uso_medio_tecnologias.png', dpi=300)
plt.show()
```

```python
# Distribuição do escore total de uso
plt.figure(figsize=(10, 6))
df['uso_total'].hist(bins=20, color='skyblue', edgecolor='black')
plt.title('Distribuição do Escore Total de Uso de IA', fontsize=14, fontweight='bold')
plt.xlabel('Escore Total (6-30)', fontsize=12)
plt.ylabel('Frequência', fontsize=12)
plt.axvline(df['uso_total'].mean(), color='red', linestyle='--', label=f'Média: {df["uso_total"].mean():.2f}')
plt.legend()
plt.tight_layout()
plt.savefig('../figuras/descritivas/distribuicao_uso_total.png', dpi=300)
plt.show()

print(f"\nMédia de uso total: {df['uso_total'].mean():.2f}")
print(f"Desvio padrão: {df['uso_total'].std():.2f}")
print(f"Mediana: {df['uso_total'].median():.2f}")
```

### 3.2 Perfis de Usuários

```python
# Distribuição de perfis de usuário
perfil_usuario_dist = df['perfil_usuario_ia'].value_counts()
print("DISTRIBUIÇÃO DE PERFIS DE USUÁRIOS")
print("="*50)
print(perfil_usuario_dist)
print(f"\nPercentual:")
print((perfil_usuario_dist / len(df) * 100).round(2))

# Visualização
plt.figure(figsize=(10, 6))
perfil_usuario_dist.plot(kind='pie', autopct='%1.1f%%', startangle=90)
plt.title('Perfis de Usuários de IA', fontsize=14, fontweight='bold')
plt.ylabel('')
plt.tight_layout()
plt.savefig('../figuras/descritivas/perfis_usuarios.png', dpi=300)
plt.show()
```

---

## 4. Análise de Confiança

### 4.1 Confiança por Domínio

```python
# Selecionar colunas de confiança
colunas_conf = [col for col in df.columns if col.startswith('conf_')]

# Estatísticas descritivas
conf_stats = df[colunas_conf].describe()
print("ESTATÍSTICAS DE CONFIANÇA POR DOMÍNIO")
print("="*70)
print(conf_stats)
```

```python
# Média de confiança por domínio
conf_medias = df[colunas_conf].mean().sort_values()

# Visualização
plt.figure(figsize=(12, 6))
conf_medias.plot(kind='barh', color='salmon')
plt.title('Nível Médio de Confiança por Domínio', fontsize=14, fontweight='bold')
plt.xlabel('Média (1=Nenhuma, 5=Total)', fontsize=12)
plt.ylabel('Domínio', fontsize=12)
plt.axvline(x=3, color='gray', linestyle='--', alpha=0.5, label='Confiança Moderada')
plt.legend()
plt.tight_layout()
plt.savefig('../figuras/descritivas/confianca_por_dominio.png', dpi=300)
plt.show()
```

```python
# Gráfico radar de confiança
from math import pi

# Preparar dados
categories = list(df[colunas_conf].columns)
values = df[colunas_conf].mean().values.tolist()
values += values[:1]  # Completar o círculo

# Criar gráfico
fig = plt.figure(figsize=(10, 10))
ax = fig.add_subplot(111, projection='polar')

# Ângulos
angles = [n / float(len(categories)) * 2 * pi for n in range(len(categories))]
angles += angles[:1]

# Plot
ax.plot(angles, values, 'o-', linewidth=2, color='blue')
ax.fill(angles, values, alpha=0.25, color='blue')
ax.set_xticks(angles[:-1])
ax.set_xticklabels(categories, size=10)
ax.set_ylim(0, 5)
plt.title('Perfil de Confiança em Decisões Automatizadas', size=14, fontweight='bold', pad=20)
plt.tight_layout()
plt.savefig('../figuras/descritivas/radar_confianca.png', dpi=300)
plt.show()
```

---

## 5. Análise de Percepções

```python
# Selecionar colunas de percepção
colunas_perc = [col for col in df.columns if col.startswith('perc_')]

# Médias
perc_medias = df[colunas_perc].mean().sort_values()

# Visualização
plt.figure(figsize=(12, 8))
perc_medias.plot(kind='barh', color=['green' if x > 3 else 'red' for x in perc_medias])
plt.title('Percepções sobre Benefícios e Riscos da IA', fontsize=14, fontweight='bold')
plt.xlabel('Média (1=Discordo, 5=Concordo)', fontsize=12)
plt.axvline(x=3, color='gray', linestyle='--', alpha=0.5, label='Neutro')
plt.legend()
plt.tight_layout()
plt.savefig('../figuras/descritivas/percepcoes_beneficios_riscos.png', dpi=300)
plt.show()
```

```python
# Comparar otimismo vs preocupação
comparacao = pd.DataFrame({
    'Otimismo': [df['indice_otimismo'].mean()],
    'Preocupação': [df['indice_preocupacao'].mean()]
})

plt.figure(figsize=(8, 6))
comparacao.T.plot(kind='bar', legend=False, color=['green', 'orange'])
plt.title('Otimismo vs Preocupação sobre IA', fontsize=14, fontweight='bold')
plt.ylabel('Média (1-5)', fontsize=12)
plt.xticks(rotation=0)
plt.ylim(0, 5)
plt.tight_layout()
plt.savefig('../figuras/descritivas/otimismo_vs_preocupacao.png', dpi=300)
plt.show()

print(f"Índice de Otimismo: {df['indice_otimismo'].mean():.2f}")
print(f"Índice de Preocupação: {df['indice_preocupacao'].mean():.2f}")
```

---

## 6. Análise de Conhecimento

```python
# Distribuição do escore de conhecimento
plt.figure(figsize=(10, 6))
df['conhec_escore_total'].value_counts().sort_index().plot(kind='bar', color='purple')
plt.title('Distribuição do Escore de Conhecimento sobre IA', fontsize=14, fontweight='bold')
plt.xlabel('Escore (0-10)', fontsize=12)
plt.ylabel('Frequência', fontsize=12)
plt.tight_layout()
plt.savefig('../figuras/descritivas/distribuicao_conhecimento.png', dpi=300)
plt.show()

print(f"\nMédia de conhecimento: {df['conhec_escore_total'].mean():.2f}")
print(f"Mediana: {df['conhec_escore_total'].median():.2f}")
print(f"Moda: {df['conhec_escore_total'].mode().values[0]}")
```

```python
# Perfis de conhecimento
perfil_conhec_dist = df['perfil_conhecimento'].value_counts()
print("\nPERFIS DE CONHECIMENTO")
print("="*50)
print(perfil_conhec_dist)
print(f"\nPercentual:")
print((perfil_conhec_dist / len(df) * 100).round(2))
```

---

## 7. Correlações

```python
# Matriz de correlação (variáveis principais)
variaveis_principais = ['uso_total', 'conf_media', 'conhec_escore_total', 
                        'indice_otimismo', 'indice_preocupacao']

correlacao = df[variaveis_principais].corr()

# Heatmap
plt.figure(figsize=(10, 8))
sns.heatmap(correlacao, annot=True, cmap='coolwarm', center=0, 
            square=True, linewidths=1, cbar_kws={"shrink": 0.8})
plt.title('Matriz de Correlação - Variáveis Principais', fontsize=14, fontweight='bold')
plt.tight_layout()
plt.savefig('../figuras/correlacoes/heatmap_correlacoes.png', dpi=300)
plt.show()
```

---

## 8. Exportar Tabelas

```python
# Criar diretório se não existir
import os
os.makedirs('../dados/tratados/tabelas', exist_ok=True)

# Exportar estatísticas descritivas
uso_stats.to_csv('../dados/tratados/tabelas/uso_stats.csv')
conf_stats.to_csv('../dados/tratados/tabelas/confianca_stats.csv')

print("✓ Tabelas exportadas com sucesso!")
```

---

## Conclusões Preliminares

[Adicionar insights principais após análise]

---

**Próximos passos:** Análise Inferencial (Notebook 03)
