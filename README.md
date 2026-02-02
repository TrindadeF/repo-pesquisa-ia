# IA na Vida Real: Percepção, Riscos e Oportunidades

[![DOI](https://img.shields.io/badge/DOI-10.xxxx%2Fxxxxx-blue)](https://doi.org/10.xxxx/xxxxx)
[![License: CC BY 4.0](https://img.shields.io/badge/License-CC%20BY%204.0-lightgrey.svg)](https://creativecommons.org/licenses/by/4.0/)
[![Status](https://img.shields.io/badge/Status-Em%20Andamento-yellow)](https://github.com)

## 📋 Sobre o Projeto

Pesquisa sobre como estudantes e o público externo percebem o uso da Inteligência Artificial no dia a dia, especialmente em educação, trabalho e decisões automatizadas. Este estudo investiga o nível de conhecimento, confiança e preocupação em relação ao uso de IA, com foco nos Objetivos de Desenvolvimento Sustentável (ODS) 4 e 16.

### 🎯 Objetivos

**Objetivo Geral:**
- Investigar o nível de conhecimento, confiança e preocupação da comunidade acadêmica e do público externo em relação ao uso de Inteligência Artificial no cotidiano.

**Objetivos Específicos:**
1. Mapear o perfil de uso de tecnologias baseadas em IA pelos participantes
2. Avaliar o nível de confiança em decisões automatizadas em diferentes contextos
3. Identificar percepções sobre benefícios e riscos associados à IA
4. Mensurar o conhecimento sobre questões éticas e técnicas (viés, privacidade, deepfakes)
5. Analisar correlações entre variáveis demográficas e percepções sobre IA
6. Avaliar o impacto de intervenção educativa sobre o conhecimento dos participantes

### 🌍 Alinhamento com ODS

Este projeto contribui diretamente para:

- **ODS 4 - Educação de Qualidade:** Promove literacia digital e alfabetização crítica sobre tecnologias de IA, essenciais para educação inclusiva e equitativa no século XXI.

- **ODS 16 - Paz, Justiça e Instituições Eficazes:** Investiga questões de transparência, accountability e justiça algorítmica, fundamentais para instituições democráticas e eficazes.

## 🔍 Problema de Pesquisa

A IA é amplamente utilizada, mas há:
- ❌ Baixo entendimento técnico sobre seu funcionamento
- ❌ Medo de substituição de empregos
- ❌ Desconhecimento de riscos (viés algorítmico, privacidade, deepfakes)

**Pergunta de Pesquisa:** Qual é o nível de conhecimento, confiança e preocupação da comunidade acadêmica e externa em relação ao uso de IA?

## 📊 Metodologia

### Desenho do Estudo
- **Tipo:** Estudo transversal descritivo-analítico (métodos mistos)
- **População:** Comunidade acadêmica e público externo brasileiro (18+ anos)
- **Amostra:** Não-probabilística por conveniência (n ≥ 200)
- **Instrumento:** Questionário online estruturado (6 blocos temáticos)
- **Intervenção:** Infográfico educativo digital
- **Análise:** Quantitativa (Python/SPSS) + Qualitativa (análise temática)

### Coleta de Dados

**Questionário Online (Google Forms/Typeform):**

1. **Perfil Sociodemográfico**
   - Idade, gênero, região, vínculo institucional, área de atuação

2. **Uso de IA**
   - Frequência de uso: ChatGPT, reconhecimento facial, recomendações, assistentes virtuais

3. **Confiança em Decisões Automatizadas**
   - Educação, saúde, justiça, crédito, recrutamento

4. **Percepções (Benefícios/Riscos)**
   - Escala Likert: substituição de empregos, privacidade, viés, regulamentação

5. **Conhecimento sobre Riscos**
   - Questões sobre viés, privacidade, deepfakes, transparência

6. **Questões Abertas**
   - Experiências, preocupações, comentários

### Intervenção Educativa

**Infográfico Digital:** "Onde a IA já decide por você"
- Aplicações cotidianas invisibilizadas
- Riscos invisíveis (viés, privacidade, filter bubbles)
- Exemplos reais de discriminação algorítmica
- **Pós-teste:** 5 questões sobre retenção do conteúdo

## 📁 Estrutura do Repositório

```
repositorio-pesquisa-ia/
│
├── README.md                          # Este arquivo
├── LICENSE                            # Licença CC BY 4.0
│
├── docs/                              # Documentação
│   ├── artigo_cientifico.pdf          # Artigo completo
│   ├── plano_pesquisa.md              # Plano detalhado
│   ├── TCLE.pdf                       # Termo de Consentimento
│   ├── infografico_educativo.pdf      # Material informativo
│   ├── relatorio_devolutiva.pdf       # Relatório para participantes
│   └── apresentacao.pdf               # Slides da pesquisa
│
├── dados/                             # Dados da pesquisa
│   ├── brutos/                        # Dados brutos (anonimizados)
│   │   └── respostas_questionario.csv
│   ├── tratados/                      # Dados processados
│   │   └── dados_limpos.csv
│   └── dicionario_dados.md            # Descrição das variáveis
│
├── analise/                           # Scripts e análises
│   ├── 01_limpeza_dados.py            # Preparação dos dados
│   ├── 02_analise_descritiva.ipynb    # Estatísticas descritivas
│   ├── 03_analise_inferencial.ipynb   # Testes estatísticos
│   ├── 04_analise_qualitativa.py      # Análise de conteúdo
│   ├── 05_visualizacoes.ipynb         # Gráficos e figuras
│   └── requirements.txt               # Dependências Python
│
├── figuras/                           # Gráficos e imagens
│   ├── grafico_uso_ia.png
│   ├── grafico_confianca.png
│   ├── heatmap_correlacoes.png
│   └── wordcloud_preocupacoes.png
│
└── instrumento/                       # Questionário
    ├── questionario_completo.pdf
    ├── questionario_google_forms.txt
    └── roteiro_infografico.md
```

## 🚀 Como Reproduzir a Pesquisa

### 1. Pré-requisitos

```bash
# Python 3.8+
python --version

# Instalar dependências
pip install -r analise/requirements.txt
```

### 2. Clonar o Repositório

```bash
git clone https://github.com/seu-usuario/repositorio-pesquisa-ia.git
cd repositorio-pesquisa-ia
```

### 3. Executar Análises

```bash
# Limpeza dos dados
python analise/01_limpeza_dados.py

# Análises estatísticas (Jupyter Notebook)
jupyter notebook analise/02_analise_descritiva.ipynb

# Gerar visualizações
jupyter notebook analise/05_visualizacoes.ipynb
```

### 4. Gerar Relatórios

Os scripts de análise geram automaticamente:
- Tabelas descritivas (CSV)
- Gráficos (PNG/PDF)
- Relatórios estatísticos (HTML/PDF)

## 📈 Principais Resultados

> **Nota:** Esta seção será atualizada após a coleta e análise dos dados.

### Resultados Preliminares

*[A ser preenchido após análise]*

## 📄 Publicações

- **Artigo Científico:** [Ver PDF](docs/artigo_cientifico.pdf)
- **Apresentações:** [Ver Slides](docs/apresentacao.pdf)
- **Devolutiva:** [Ver Relatório](docs/relatorio_devolutiva.pdf)

## 🤝 Como Contribuir

Contribuições são bem-vindas! Por favor:

1. Fork o projeto
2. Crie uma branch para sua feature (`git checkout -b feature/NovaAnalise`)
3. Commit suas mudanças (`git commit -m 'Adiciona nova análise'`)
4. Push para a branch (`git push origin feature/NovaAnalise`)
5. Abra um Pull Request

## 📧 Contato

**Pesquisador(a) Principal:** [Seu Nome]
- Email: seuemail@instituicao.edu.br
- ORCID: [0000-0000-0000-0000]
- Instituição: [Nome da Instituição]

**Orientador(a):** [Nome do Orientador]
- Email: orientador@instituicao.edu.br

## 📜 Licença

Este projeto está sob a licença Creative Commons Attribution 4.0 International (CC BY 4.0).

Você é livre para:
- **Compartilhar** — copiar e redistribuir o material em qualquer meio ou formato
- **Adaptar** — remixar, transformar e criar a partir do material

Sob os seguintes termos:
- **Atribuição** — Você deve dar o crédito apropriado, prover um link para a licença e indicar se mudanças foram feitas.

[Ver licença completa](LICENSE)

## 🙏 Agradecimentos

- Participantes da pesquisa
- [Nome da Instituição]
- Agências de fomento: [se aplicável]
- Comunidade open source

## 📚 Referências Principais

- Crawford, K. (2021). *Atlas of AI*. Yale University Press.
- Noble, S. U. (2018). *Algorithms of Oppression*. NYU Press.
- O'Neil, C. (2016). *Weapons of Math Destruction*. Crown.
- Benjamin, R. (2019). *Race After Technology*. Polity Press.
- Eubanks, V. (2018). *Automating Inequality*. St. Martin's Press.

---

<div align="center">

**⭐ Se este projeto foi útil para você, considere dar uma estrela!**

[![GitHub stars](https://img.shields.io/github/stars/seu-usuario/repositorio-pesquisa-ia?style=social)](https://github.com/seu-usuario/repositorio-pesquisa-ia)

</div>
