# Dicionário de Dados

## Descrição Geral

Este documento descreve todas as variáveis coletadas na pesquisa "Percepção Social sobre o Uso da Inteligência Artificial". Os dados são armazenados em formato CSV com codificação UTF-8.

---

## BLOCO 1: PERFIL SOCIODEMOGRÁFICO

### id_participante
- **Tipo:** String
- **Descrição:** Identificador único anônimo do participante
- **Formato:** UUID gerado automaticamente
- **Exemplo:** "a3b5c7d9-1234-5678-90ab-cdef12345678"

### faixa_etaria
- **Tipo:** Categórica ordinal
- **Descrição:** Faixa etária do participante
- **Valores possíveis:**
  - 1 = 18-24 anos
  - 2 = 25-34 anos
  - 3 = 35-44 anos
  - 4 = 45-54 anos
  - 5 = 55 anos ou mais
- **Missing:** 99

### genero
- **Tipo:** Categórica nominal
- **Descrição:** Identidade de gênero autodeclarada
- **Valores possíveis:**
  - 1 = Feminino/Mulher
  - 2 = Masculino/Homem
  - 3 = Não-binário
  - 4 = Prefiro não informar
  - 5 = Outro (texto livre)
- **Missing:** 99
- **Nota:** Resposta aberta foi categorizada pós-coleta

### regiao
- **Tipo:** Categórica nominal
- **Descrição:** Região geográfica do Brasil
- **Valores possíveis:**
  - 1 = Norte
  - 2 = Nordeste
  - 3 = Centro-Oeste
  - 4 = Sudeste
  - 5 = Sul
  - 6 = Exterior
- **Missing:** 99

### estado
- **Tipo:** String (2 caracteres)
- **Descrição:** Unidade federativa (sigla)
- **Exemplo:** "RJ", "SP", "BA"
- **Missing:** "NA"

### vinculo_institucional
- **Tipo:** Categórica nominal
- **Descrição:** Tipo de vínculo do participante
- **Valores possíveis:**
  - 1 = Estudante de graduação
  - 2 = Estudante de pós-graduação (mestrado/doutorado)
  - 3 = Docente/Professor(a)
  - 4 = Profissional (mercado de trabalho)
  - 5 = Desempregado(a)
  - 6 = Aposentado(a)
  - 7 = Outro
- **Missing:** 99

### area_atuacao
- **Tipo:** Categórica nominal
- **Descrição:** Área de formação/atuação principal
- **Valores possíveis:**
  - 1 = Ciências Exatas e Tecnologia
  - 2 = Ciências Humanas e Sociais
  - 3 = Ciências Biológicas e da Natureza
  - 4 = Ciências da Saúde
  - 5 = Artes e Design
  - 6 = Multidisciplinar
  - 7 = Sem formação superior
  - 8 = Outro
- **Missing:** 99

### nivel_educacional
- **Tipo:** Categórica ordinal
- **Descrição:** Maior nível de escolaridade completo
- **Valores possíveis:**
  - 1 = Ensino médio completo
  - 2 = Ensino superior incompleto
  - 3 = Ensino superior completo
  - 4 = Pós-graduação lato sensu (especialização)
  - 5 = Mestrado
  - 6 = Doutorado
  - 7 = Pós-doutorado
- **Missing:** 99

---

## BLOCO 2: USO DE TECNOLOGIAS DE IA

**Escala de frequência:**
- 1 = Nunca
- 2 = Raramente (menos de 1x por mês)
- 3 = Ocasionalmente (1-3x por mês)
- 4 = Frequentemente (várias vezes por semana)
- 5 = Diariamente
- Missing: 99

### uso_assistentes_virtuais
- **Tipo:** Ordinal (1-5)
- **Descrição:** Frequência de uso de assistentes virtuais (Siri, Alexa, Google Assistant)

### uso_chatbots
- **Tipo:** Ordinal (1-5)
- **Descrição:** Frequência de uso de chatbots/LLMs (ChatGPT, Claude, Gemini, Copilot)

### uso_recomendacao
- **Tipo:** Ordinal (1-5)
- **Descrição:** Frequência de uso de sistemas de recomendação (Netflix, Spotify, YouTube, Amazon)

### uso_reconhecimento_facial
- **Tipo:** Ordinal (1-5)
- **Descrição:** Frequência de uso de reconhecimento facial (desbloqueio, apps de foto)

### uso_traducao
- **Tipo:** Ordinal (1-5)
- **Descrição:** Frequência de uso de tradução automática (Google Translate, DeepL)

### uso_filtros
- **Tipo:** Ordinal (1-5)
- **Descrição:** Frequência de uso de filtros e correções automáticas (texto, imagem)

### uso_total
- **Tipo:** Numérica contínua
- **Descrição:** Soma dos escores de uso (range: 6-30)
- **Cálculo:** Soma de todas as variáveis uso_*

---

## BLOCO 3: CONFIANÇA EM DECISÕES AUTOMATIZADAS

**Escala Likert:**
- 1 = Nenhuma confiança
- 2 = Pouca confiança
- 3 = Confiança moderada
- 4 = Muita confiança
- 5 = Total confiança
- Missing: 99

### conf_educacao
- **Tipo:** Ordinal (1-5)
- **Descrição:** Confiança em recomendações de conteúdo educacional por IA

### conf_avaliacao
- **Tipo:** Ordinal (1-5)
- **Descrição:** Confiança em avaliação automatizada de trabalhos acadêmicos

### conf_recrutamento
- **Tipo:** Ordinal (1-5)
- **Descrição:** Confiança em sistemas de recrutamento/RH baseados em IA

### conf_saude
- **Tipo:** Ordinal (1-5)
- **Descrição:** Confiança em diagnósticos médicos auxiliados por IA

### conf_justica
- **Tipo:** Ordinal (1-5)
- **Descrição:** Confiança em decisões judiciais baseadas em algoritmos

### conf_credito
- **Tipo:** Ordinal (1-5)
- **Descrição:** Confiança em sistemas de crédito e scoring financeiro

### conf_moderacao
- **Tipo:** Ordinal (1-5)
- **Descrição:** Confiança em moderação de conteúdo em redes sociais

### conf_media
- **Tipo:** Numérica contínua
- **Descrição:** Média dos escores de confiança (range: 1-5)
- **Cálculo:** Média de todas as variáveis conf_*

---

## BLOCO 4: PERCEPÇÕES SOBRE BENEFÍCIOS E RISCOS

**Escala Likert:**
- 1 = Discordo totalmente
- 2 = Discordo parcialmente
- 3 = Neutro/Indeciso
- 4 = Concordo parcialmente
- 5 = Concordo totalmente
- Missing: 99

### perc_educacao_acessivel
- **Tipo:** Ordinal (1-5)
- **Descrição:** "IA tornará a educação mais acessível e personalizada"

### perc_substituicao_emprego
- **Tipo:** Ordinal (1-5)
- **Descrição:** "IA substituirá muitos empregos nos próximos 10 anos"

### perc_imparcialidade
- **Tipo:** Ordinal (1-5)
- **Descrição:** "IA pode tomar decisões mais imparciais que humanos"

### perc_preocupacao_privacidade
- **Tipo:** Ordinal (1-5)
- **Descrição:** "Preocupo-me com privacidade em sistemas de IA"

### perc_ameaca_existencial
- **Tipo:** Ordinal (1-5)
- **Descrição:** "IA representa ameaça existencial à humanidade"

### perc_beneficios_superam_riscos
- **Tipo:** Ordinal (1-5)
- **Descrição:** "Benefícios de IA superam seus riscos"

### perc_necessidade_regulacao
- **Tipo:** Ordinal (1-5)
- **Descrição:** "IA deveria ser mais regulamentada governamentalmente"

### perc_confianca_empresas
- **Tipo:** Ordinal (1-5)
- **Descrição:** "Confio que empresas usam IA de forma ética"

---

## BLOCO 5: CONHECIMENTO SOBRE QUESTÕES CRÍTICAS

**Tipo:** Dicotômicas (correto/incorreto)
- 1 = Resposta correta
- 0 = Resposta incorreta
- Missing: 99

### conhec_definicao
- **Descrição:** Compreensão correta sobre o que é IA

### conhec_viés
- **Descrição:** Conhecimento sobre viés algorítmico

### conhec_privacidade
- **Descrição:** Compreensão sobre riscos de privacidade

### conhec_deepfake
- **Descrição:** Conhecimento sobre deepfakes

### conhec_transparencia
- **Descrição:** Compreensão sobre problema da "caixa preta"

### conhec_lgpd
- **Descrição:** Conhecimento sobre LGPD e dados pessoais

### conhec_discriminacao
- **Descrição:** Conhecimento sobre casos reais de discriminação

### conhec_explicabilidade
- **Descrição:** Compreensão sobre explicabilidade de IA

### conhec_dados_treinamento
- **Descrição:** Conhecimento sobre como IA aprende

### conhec_governanca
- **Descrição:** Compreensão sobre necessidade de governança

### conhec_escore_total
- **Tipo:** Numérica discreta
- **Descrição:** Soma de respostas corretas (range: 0-10)
- **Cálculo:** Soma de todas as variáveis conhec_*

---

## BLOCO 6: QUESTÕES ABERTAS

### experiencia_ia
- **Tipo:** Texto livre
- **Descrição:** Descrição de situação em que IA afetou o participante
- **Missing:** "NA"

### maior_preocupacao
- **Tipo:** Texto livre
- **Descrição:** Maior preocupação em relação ao avanço da IA
- **Missing:** "NA"

### comentarios_adicionais
- **Tipo:** Texto livre
- **Descrição:** Comentários livres do participante
- **Missing:** "NA"

---

## INTERVENÇÃO EDUCATIVA

### pos_teste_q1 a pos_teste_q5
- **Tipo:** Dicotômicas (correto/incorreto)
- **Descrição:** Respostas às 5 questões pós-intervenção
- **Valores:** 1 = correto, 0 = incorreto
- **Missing:** 99

### pos_teste_escore
- **Tipo:** Numérica discreta
- **Descrição:** Total de acertos no pós-teste (range: 0-5)
- **Cálculo:** Soma de pos_teste_q1 a pos_teste_q5

### ganho_aprendizagem
- **Tipo:** Numérica contínua
- **Descrição:** Diferença entre pós-teste e conhecimento prévio
- **Cálculo:** (pos_teste_escore / 5) - (conhec_escore_total / 10)
- **Range:** -1 a 1

---

## VARIÁVEIS DERIVADAS E ÍNDICES

### perfil_usuario_ia
- **Tipo:** Categórica ordinal
- **Descrição:** Perfil de uso agregado
- **Valores:**
  - 1 = Não usuário (uso_total 6-12)
  - 2 = Usuário leve (uso_total 13-18)
  - 3 = Usuário moderado (uso_total 19-24)
  - 4 = Usuário intensivo (uso_total 25-30)

### perfil_confianca
- **Tipo:** Categórica ordinal
- **Descrição:** Nível geral de confiança em IA
- **Valores:**
  - 1 = Baixa confiança (conf_media < 2.0)
  - 2 = Confiança moderada (2.0 ≤ conf_media < 3.5)
  - 3 = Alta confiança (conf_media ≥ 3.5)

### perfil_conhecimento
- **Tipo:** Categórica ordinal
- **Descrição:** Nível de conhecimento sobre IA
- **Valores:**
  - 1 = Baixo conhecimento (conhec_escore_total 0-3)
  - 2 = Conhecimento moderado (conhec_escore_total 4-7)
  - 3 = Alto conhecimento (conhec_escore_total 8-10)

### indice_otimismo
- **Tipo:** Numérica contínua
- **Descrição:** Média de itens positivos sobre IA
- **Cálculo:** Média de (perc_educacao_acessivel, perc_imparcialidade, perc_beneficios_superam_riscos)
- **Range:** 1-5

### indice_preocupacao
- **Tipo:** Numérica contínua
- **Descrição:** Média de itens de preocupação sobre IA
- **Cálculo:** Média de (perc_substituicao_emprego, perc_preocupacao_privacidade, perc_ameaca_existencial)
- **Range:** 1-5

---

## METADADOS DE COLETA

### timestamp_inicio
- **Tipo:** DateTime
- **Descrição:** Data e hora de início do questionário
- **Formato:** YYYY-MM-DD HH:MM:SS

### timestamp_fim
- **Tipo:** DateTime
- **Descrição:** Data e hora de conclusão do questionário
- **Formato:** YYYY-MM-DD HH:MM:SS

### tempo_resposta_min
- **Tipo:** Numérica contínua
- **Descrição:** Tempo total de resposta em minutos
- **Cálculo:** (timestamp_fim - timestamp_inicio) / 60

### dispositivo
- **Tipo:** Categórica nominal
- **Descrição:** Tipo de dispositivo usado
- **Valores:**
  - 1 = Desktop/Notebook
  - 2 = Smartphone
  - 3 = Tablet
  - 4 = Outro

### questionario_completo
- **Tipo:** Booleana
- **Descrição:** Indica se questionário foi completado
- **Valores:** TRUE = completo (≥80% de respostas), FALSE = incompleto

---

## NOTAS SOBRE TRATAMENTO DE DADOS

### Dados Faltantes (Missing)
- Numéricos: codificados como 99
- Texto: codificados como "NA"
- Análises excluem missings ou utilizam imputação quando apropriado

### Outliers
- Tempo de resposta < 3 min ou > 60 min são flagados para revisão
- Análise de consistência identifica padrões suspeitos

### Anonimização
- IPs não são coletados
- Timestamps são generalizados (dia, não hora exata) em publicações
- Respostas abertas são revisadas para remoção de informações identificáveis

### Conformidade LGPD
- Dados armazenados em território nacional
- Acesso restrito a pesquisadores autorizados
- Retenção por 5 anos, depois descarte seguro
- Participantes podem solicitar acesso/exclusão de seus dados

---

**Última atualização:** Fevereiro 2026  
**Versão:** 1.0  
**Responsável:** [Nome do Pesquisador]
