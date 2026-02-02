#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""
Script 01: Limpeza e Preparação dos Dados
Pesquisa: Percepção Social sobre IA

Este script:
1. Carrega dados brutos do questionário
2. Realiza limpeza e validação
3. Cria variáveis derivadas
4. Exporta dados tratados
"""

import pandas as pd
import numpy as np
from datetime import datetime
import warnings
warnings.filterwarnings('ignore')

# =====================================================
# CONFIGURAÇÕES
# =====================================================

# Caminhos dos arquivos
DADOS_BRUTOS = '../dados/brutos/respostas_questionario.csv'
DADOS_TRATADOS = '../dados/tratados/dados_limpos.csv'
LOG_LIMPEZA = '../dados/tratados/log_limpeza.txt'

# Valores de missing
MISSING_VALUES = [99, 'NA', '', None, 'nan']

# =====================================================
# FUNÇÕES AUXILIARES
# =====================================================

def carregar_dados(caminho):
    """Carrega dados brutos do CSV"""
    print(f"Carregando dados de: {caminho}")
    try:
        df = pd.read_csv(caminho, na_values=MISSING_VALUES)
        print(f"✓ {len(df)} respostas carregadas")
        return df
    except FileNotFoundError:
        print(f"✗ Arquivo não encontrado: {caminho}")
        return None
    except Exception as e:
        print(f"✗ Erro ao carregar dados: {e}")
        return None


def validar_questionarios(df):
    """Identifica questionários incompletos ou inválidos"""
    print("\n--- VALIDAÇÃO DE QUESTIONÁRIOS ---")
    
    # Percentual de respostas por participante
    n_variaveis = len(df.columns) - 3  # Excluindo timestamp e metadata
    df['perc_completude'] = df.notna().sum(axis=1) / n_variaveis * 100
    
    # Questionários incompletos (<80%)
    incompletos = df[df['perc_completude'] < 80]
    print(f"Questionários incompletos (<80%): {len(incompletos)}")
    
    # Tempo de resposta suspeito (muito rápido ou muito lento)
    tempo_min = df['tempo_resposta_min']
    rapidos = df[tempo_min < 3]
    lentos = df[tempo_min > 60]
    print(f"Respostas muito rápidas (<3 min): {len(rapidos)}")
    print(f"Respostas muito lentas (>60 min): {len(lentos)}")
    
    # Padrões de resposta consistentes (mesma resposta em todas as Likert)
    colunas_likert = [col for col in df.columns if col.startswith('conf_') or col.startswith('perc_')]
    df['variancia_likert'] = df[colunas_likert].var(axis=1)
    sem_variacao = df[df['variancia_likert'] == 0]
    print(f"Respostas sem variação em escalas Likert: {len(sem_variacao)}")
    
    # Criar flag de validade
    df['questionario_valido'] = True
    df.loc[df['perc_completude'] < 80, 'questionario_valido'] = False
    df.loc[tempo_min < 3, 'questionario_valido'] = False
    df.loc[df['variancia_likert'] == 0, 'questionario_valido'] = False
    
    invalidos_total = len(df[~df['questionario_valido']])
    print(f"\nTotal de questionários inválidos: {invalidos_total}")
    print(f"Questionários válidos: {len(df[df['questionario_valido']])}")
    
    return df


def criar_variaveis_derivadas(df):
    """Cria índices e variáveis agregadas"""
    print("\n--- CRIANDO VARIÁVEIS DERIVADAS ---")
    
    # 1. Escore total de uso de IA
    colunas_uso = [col for col in df.columns if col.startswith('uso_')]
    df['uso_total'] = df[colunas_uso].sum(axis=1)
    print("✓ uso_total criada")
    
    # 2. Média de confiança
    colunas_conf = [col for col in df.columns if col.startswith('conf_')]
    df['conf_media'] = df[colunas_conf].mean(axis=1)
    print("✓ conf_media criada")
    
    # 3. Escore total de conhecimento
    colunas_conhec = [col for col in df.columns if col.startswith('conhec_') and col != 'conhec_escore_total']
    df['conhec_escore_total'] = df[colunas_conhec].sum(axis=1)
    print("✓ conhec_escore_total criada")
    
    # 4. Índice de otimismo
    df['indice_otimismo'] = df[['perc_educacao_acessivel', 
                                  'perc_imparcialidade', 
                                  'perc_beneficios_superam_riscos']].mean(axis=1)
    print("✓ indice_otimismo criada")
    
    # 5. Índice de preocupação
    df['indice_preocupacao'] = df[['perc_substituicao_emprego', 
                                     'perc_preocupacao_privacidade', 
                                     'perc_ameaca_existencial']].mean(axis=1)
    print("✓ indice_preocupacao criada")
    
    # 6. Perfil de usuário de IA
    def classificar_uso(score):
        if pd.isna(score):
            return np.nan
        elif score <= 12:
            return 'Não usuário'
        elif score <= 18:
            return 'Usuário leve'
        elif score <= 24:
            return 'Usuário moderado'
        else:
            return 'Usuário intensivo'
    
    df['perfil_usuario_ia'] = df['uso_total'].apply(classificar_uso)
    print("✓ perfil_usuario_ia criada")
    
    # 7. Perfil de confiança
    def classificar_confianca(score):
        if pd.isna(score):
            return np.nan
        elif score < 2.0:
            return 'Baixa confiança'
        elif score < 3.5:
            return 'Confiança moderada'
        else:
            return 'Alta confiança'
    
    df['perfil_confianca'] = df['conf_media'].apply(classificar_confianca)
    print("✓ perfil_confianca criada")
    
    # 8. Perfil de conhecimento
    def classificar_conhecimento(score):
        if pd.isna(score):
            return np.nan
        elif score <= 3:
            return 'Baixo conhecimento'
        elif score <= 7:
            return 'Conhecimento moderado'
        else:
            return 'Alto conhecimento'
    
    df['perfil_conhecimento'] = df['conhec_escore_total'].apply(classificar_conhecimento)
    print("✓ perfil_conhecimento criada")
    
    # 9. Ganho de aprendizagem (pós-intervenção)
    if 'pos_teste_escore' in df.columns:
        df['ganho_aprendizagem'] = (df['pos_teste_escore'] / 5) - (df['conhec_escore_total'] / 10)
        print("✓ ganho_aprendizagem criada")
    
    return df


def tratar_outliers(df):
    """Identifica e trata outliers"""
    print("\n--- TRATAMENTO DE OUTLIERS ---")
    
    # Outliers em tempo de resposta
    Q1 = df['tempo_resposta_min'].quantile(0.25)
    Q3 = df['tempo_resposta_min'].quantile(0.75)
    IQR = Q3 - Q1
    limite_inferior = Q1 - 1.5 * IQR
    limite_superior = Q3 + 1.5 * IQR
    
    outliers_tempo = df[(df['tempo_resposta_min'] < limite_inferior) | 
                        (df['tempo_resposta_min'] > limite_superior)]
    print(f"Outliers em tempo de resposta: {len(outliers_tempo)}")
    
    # Flag outliers mas não remove (análise de sensibilidade)
    df['outlier_tempo'] = False
    df.loc[outliers_tempo.index, 'outlier_tempo'] = True
    
    return df


def anonimizar_dados(df):
    """Remove/generaliza informações identificáveis"""
    print("\n--- ANONIMIZAÇÃO ---")
    
    # Generalizar timestamps (manter apenas data, não hora)
    if 'timestamp_inicio' in df.columns:
        df['data_coleta'] = pd.to_datetime(df['timestamp_inicio']).dt.date
        df = df.drop(columns=['timestamp_inicio', 'timestamp_fim'])
        print("✓ Timestamps generalizados")
    
    # Verificar respostas abertas por informações sensíveis
    # (este processo seria manual ou com NLP mais sofisticado)
    if 'experiencia_ia' in df.columns:
        print("⚠ Revisar manualmente respostas abertas para informações identificáveis")
    
    return df


def gerar_estatisticas_descritivas(df):
    """Gera estatísticas descritivas básicas"""
    print("\n--- ESTATÍSTICAS DESCRITIVAS ---")
    
    print(f"\nTotal de participantes: {len(df)}")
    print(f"Questionários válidos: {df['questionario_valido'].sum()}")
    
    # Distribuição por gênero
    if 'genero' in df.columns:
        print("\nDistribuição por gênero:")
        print(df['genero'].value_counts())
    
    # Distribuição por faixa etária
    if 'faixa_etaria' in df.columns:
        print("\nDistribuição por faixa etária:")
        print(df['faixa_etaria'].value_counts().sort_index())
    
    # Distribuição por região
    if 'regiao' in df.columns:
        print("\nDistribuição por região:")
        print(df['regiao'].value_counts())
    
    # Estatísticas de uso
    print(f"\nUso médio de IA: {df['uso_total'].mean():.2f} (DP={df['uso_total'].std():.2f})")
    print(f"Confiança média: {df['conf_media'].mean():.2f} (DP={df['conf_media'].std():.2f})")
    print(f"Conhecimento médio: {df['conhec_escore_total'].mean():.2f} (DP={df['conhec_escore_total'].std():.2f})")
    
    return df


def exportar_dados(df, caminho):
    """Exporta dados tratados"""
    print(f"\n--- EXPORTANDO DADOS TRATADOS ---")
    
    # Remover colunas temporárias
    colunas_remover = ['perc_completude', 'variancia_likert']
    df = df.drop(columns=[col for col in colunas_remover if col in df.columns])
    
    # Exportar apenas questionários válidos
    df_validos = df[df['questionario_valido']].copy()
    
    try:
        df_validos.to_csv(caminho, index=False, encoding='utf-8')
        print(f"✓ {len(df_validos)} questionários válidos exportados para: {caminho}")
    except Exception as e:
        print(f"✗ Erro ao exportar: {e}")
    
    return df_validos


def gerar_log(df, caminho_log):
    """Gera log do processo de limpeza"""
    with open(caminho_log, 'w', encoding='utf-8') as f:
        f.write("=" * 60 + "\n")
        f.write("LOG DE LIMPEZA E PREPARAÇÃO DE DADOS\n")
        f.write("Pesquisa: Percepção Social sobre IA\n")
        f.write(f"Data: {datetime.now().strftime('%Y-%m-%d %H:%M:%S')}\n")
        f.write("=" * 60 + "\n\n")
        
        f.write(f"Total de respostas originais: {len(df)}\n")
        f.write(f"Questionários válidos: {df['questionario_valido'].sum()}\n")
        f.write(f"Questionários excluídos: {len(df[~df['questionario_valido']])}\n\n")
        
        f.write("Motivos de exclusão:\n")
        f.write(f"- Incompletos (<80%): {len(df[df['perc_completude'] < 80])}\n")
        f.write(f"- Muito rápidos (<3 min): {len(df[df['tempo_resposta_min'] < 3])}\n")
        f.write(f"- Sem variação em Likert: {len(df[df['variancia_likert'] == 0])}\n\n")
        
        f.write("Variáveis criadas:\n")
        f.write("- uso_total\n")
        f.write("- conf_media\n")
        f.write("- conhec_escore_total\n")
        f.write("- indice_otimismo\n")
        f.write("- indice_preocupacao\n")
        f.write("- perfil_usuario_ia\n")
        f.write("- perfil_confianca\n")
        f.write("- perfil_conhecimento\n")
        f.write("- ganho_aprendizagem\n\n")
        
        f.write("=" * 60 + "\n")
    
    print(f"✓ Log salvo em: {caminho_log}")


# =====================================================
# PIPELINE PRINCIPAL
# =====================================================

def main():
    """Executa pipeline completo de limpeza"""
    print("\n" + "=" * 60)
    print("PIPELINE DE LIMPEZA E PREPARAÇÃO DE DADOS")
    print("=" * 60 + "\n")
    
    # 1. Carregar dados
    df = carregar_dados(DADOS_BRUTOS)
    if df is None:
        return
    
    # 2. Validar questionários
    df = validar_questionarios(df)
    
    # 3. Criar variáveis derivadas
    df = criar_variaveis_derivadas(df)
    
    # 4. Tratar outliers
    df = tratar_outliers(df)
    
    # 5. Anonimizar
    df = anonimizar_dados(df)
    
    # 6. Estatísticas descritivas
    df = gerar_estatisticas_descritivas(df)
    
    # 7. Exportar dados tratados
    df_final = exportar_dados(df, DADOS_TRATADOS)
    
    # 8. Gerar log
    gerar_log(df, LOG_LIMPEZA)
    
    print("\n" + "=" * 60)
    print("LIMPEZA CONCLUÍDA COM SUCESSO!")
    print("=" * 60 + "\n")
    
    return df_final


if __name__ == "__main__":
    dados_limpos = main()
