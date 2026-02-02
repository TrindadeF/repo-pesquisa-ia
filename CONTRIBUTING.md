# Guia de Contribuição

Obrigado pelo interesse em contribuir com esta pesquisa! Este documento descreve como você pode colaborar.

## 🤝 Como Contribuir

### Tipos de Contribuição

1. **Análises Adicionais**
   - Novas visualizações
   - Testes estatísticos complementares
   - Análises de subgrupos

2. **Melhorias na Documentação**
   - Correções de typos
   - Esclarecimentos
   - Traduções

3. **Código**
   - Otimizações de scripts
   - Novas funcionalidades
   - Correção de bugs

4. **Dados**
   - Relato de inconsistências
   - Sugestões de variáveis derivadas

## 📝 Processo de Contribuição

### 1. Fork e Clone

```bash
# Fork no GitHub (botão Fork)
git clone https://github.com/seu-usuario/repositorio-pesquisa-ia.git
cd repositorio-pesquisa-ia
```

### 2. Crie uma Branch

```bash
git checkout -b feature/minha-contribuicao
```

**Convenção de nomes:**
- `feature/` - Nova funcionalidade
- `fix/` - Correção de bug
- `docs/` - Documentação
- `analysis/` - Nova análise

### 3. Faça suas Mudanças

- Siga o estilo de código existente
- Comente seu código
- Adicione docstrings
- Teste suas mudanças

### 4. Commit

```bash
git add .
git commit -m "Tipo: Descrição clara da mudança"
```

**Exemplos de commits:**
```
feat: Adiciona análise de clusters de perfis
fix: Corrige cálculo de ganho de aprendizagem
docs: Atualiza README com novos resultados
analysis: Inclui regressão logística multivariada
```

### 5. Push e Pull Request

```bash
git push origin feature/minha-contribuicao
```

No GitHub:
1. Vá para seu fork
2. Clique em "Pull Request"
3. Descreva suas mudanças detalhadamente
4. Aguarde revisão

## 🎨 Padrões de Código

### Python

```python
# Use type hints
def calcular_media(valores: list[float]) -> float:
    """
    Calcula média de uma lista de valores.
    
    Args:
        valores: Lista de valores numéricos
        
    Returns:
        Média dos valores
    """
    return sum(valores) / len(valores)
```

### Notebooks

- Células devem ter títulos Markdown
- Comentar código complexo
- Limpar outputs antes de commit
- Rodar do início ao fim antes de commit

### Visualizações

```python
# Configure tamanho e DPI
plt.figure(figsize=(10, 6), dpi=300)

# Adicione título e labels
plt.title("Título Claro", fontsize=14)
plt.xlabel("Eixo X", fontsize=12)
plt.ylabel("Eixo Y", fontsize=12)

# Adicione legenda
plt.legend(loc='best')

# Salve em alta qualidade
plt.savefig("figura.png", dpi=300, bbox_inches='tight')
```

## 📊 Análises Adicionais Sugeridas

### Quantitativas
- [ ] Análise fatorial confirmatória
- [ ] Modelagem de equações estruturais
- [ ] Análise de clusters (k-means, hierárquica)
- [ ] Regressão multinível (se houver dados agrupados)
- [ ] Análise de mediação/moderação
- [ ] Séries temporais (se coletar dados longitudinais)

### Qualitativas
- [ ] Análise de discurso
- [ ] Mineração de texto com NLP avançado
- [ ] Análise de sentimento
- [ ] Topic modeling (LDA)
- [ ] Network analysis de co-ocorrências

### Visualizações
- [ ] Dashboard interativo (Dash/Streamlit)
- [ ] Mapas geográficos de percepções
- [ ] Sankey diagrams de fluxos
- [ ] Gráficos animados (evolution over time)

## 🔍 Revisão de Código

Ao revisar Pull Requests, verifique:

- [ ] Código roda sem erros
- [ ] Documentação adequada
- [ ] Testes (se aplicável)
- [ ] Resultados fazem sentido
- [ ] Seguiu padrões estabelecidos
- [ ] Não expôs dados sensíveis

## 🐛 Reportando Issues

Ao reportar problemas:

1. **Título claro:** "Bug: Script X falha com dados Y"
2. **Descrição detalhada:**
   - O que você tentou fazer
   - O que esperava que acontecesse
   - O que realmente aconteceu
3. **Código para reproduzir** (se aplicável)
4. **Ambiente:**
   ```
   Python: 3.10.2
   Pandas: 2.1.4
   OS: Ubuntu 22.04
   ```
5. **Screenshots** (se relevante)

## 💬 Código de Conduta

### Nossos Compromissos

- 🤝 Ser acolhedor e inclusivo
- 🌈 Respeitar diversidade de perspectivas
- 🎓 Aceitar críticas construtivas
- 📚 Focar no melhor para a comunidade
- 💙 Mostrar empatia

### Comportamentos Inaceitáveis

- ❌ Linguagem ou imagens sexualizadas
- ❌ Trolling, insultos ou ataques pessoais
- ❌ Assédio público ou privado
- ❌ Publicar informações privadas de outros
- ❌ Conduta antiética ou não profissional

## 📬 Contato

Dúvidas sobre contribuições?

- **Email:** [email@instituicao.edu.br]
- **Issues:** Use a aba Issues do GitHub
- **Discussões:** Aba Discussions do GitHub

## 📜 Licença de Contribuições

Ao contribuir, você concorda que suas contribuições serão licenciadas sob a mesma licença do projeto (CC BY 4.0).

## 🙏 Reconhecimento

Todos os contribuidores serão reconhecidos:
- Na seção de Agradecimentos do README
- Em publicações derivadas (quando aplicável)
- No arquivo CONTRIBUTORS.md

---

**Obrigado por ajudar a tornar esta pesquisa melhor!** 🚀
