# Figuras e Visualizações

Esta pasta contém todos os gráficos e visualizações gerados durante a análise dos dados.

## Estrutura Sugerida

```
figuras/
├── descritivas/           # Estatísticas descritivas
│   ├── grafico_uso_ia.png
│   ├── distribuicao_confianca.png
│   └── perfil_participantes.png
│
├── correlacoes/           # Análises de associação
│   ├── heatmap_correlacoes.png
│   └── scatter_uso_confianca.png
│
├── comparacoes/           # Comparações entre grupos
│   ├── confianca_por_area.png
│   ├── conhecimento_por_idade.png
│   └── uso_por_regiao.png
│
├── qualitativas/          # Análise de dados qualitativos
│   ├── wordcloud_preocupacoes.png
│   ├── temas_emergentes.png
│   └── citacoes_destaque.png
│
├── intervencao/           # Resultados da intervenção
│   ├── pre_pos_conhecimento.png
│   └── ganho_aprendizagem.png
│
└── para_publicacao/       # Versões finais em alta resolução
    └── figura_X.pdf
```

## Formatos

- **PNG** (300 DPI): Para inclusão em apresentações e web
- **PDF**: Para publicações científicas (vetorial)
- **SVG**: Para edição posterior

## Paleta de Cores

Para manter consistência visual, utilize:

- **Primária:** #2C3E50 (azul escuro)
- **Secundária:** #E74C3C (vermelho)
- **Destaque:** #3498DB (azul claro)
- **Positivo:** #27AE60 (verde)
- **Neutro:** #95A5A6 (cinza)

## Diretrizes

1. Todas as figuras devem ter:
   - Título claro e descritivo
   - Eixos rotulados com unidades
   - Legenda quando necessário
   - Fonte legível (mínimo 10pt)
   - Contraste adequado

2. Seguir princípios de acessibilidade:
   - Não usar apenas cor para diferenciar
   - Adicionar padrões ou texturas
   - Testar em escala de cinza

3. Incluir nota de fonte:
   - "Fonte: Pesquisa Percepção de IA, 2026 (n=XXX)"

## Scripts de Geração

Os gráficos são gerados por:
- `analise/05_visualizacoes.ipynb`
- `analise/05_visualizacoes.py`

## Licença

Figuras licenciadas sob CC BY 4.0 - livre para usar com atribuição.
