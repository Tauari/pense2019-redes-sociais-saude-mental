# Redes sociais e saúde emocional de adolescentes na PeNSE 2019

Projeto da disciplina de Mineração de Dados (Fatec).
Grupo: Sarai Vallejo, Tauari Costa e Vitor Hugo.

## Descrição

O projeto investiga como o tempo de tela e as experiências negativas nas redes sociais (cyberbullying) se relacionam com a saúde emocional de adolescentes brasileiros.

Usamos os microdados da Pesquisa Nacional de Saúde do Escolar (PeNSE) 2019, do IBGE, com 124.898 alunos de 13 a 17 anos, e duas técnicas de aprendizado não supervisionado. No agrupamento, comparamos o K-means com o hierárquico aglomerativo (Ward) e escolhemos o número de grupos pelo coeficiente de silhueta e pelo método do cotovelo. Nas regras de associação, usamos o Apriori e medimos as regras por suporte, confiança e lift.

## Principais resultados

- O K-means com k = 2 separou um grupo de sofrimento emocional alto, com 39% dos alunos. Nele, 25,5% sofreram cyberbullying, contra 4,5% no outro grupo, e 40,8% passam mais de 5 h por dia em telas, contra 25,2%.
- A regra mais forte foi cyberbullying + mulher + mais de 5 h de tela → triste com frequência, com confiança de 74% e lift de 2,35.
- O tempo de tela sozinho não gerou nenhuma regra. Sofrer ofensas nas redes pesou mais que o tempo de uso.

## Estrutura

| Pasta/arquivo | Conteúdo |
|---|---|
| `notebooks/01_exploracao_preprocessamento.ipynb` | Exploração, seleção de atributos, tratamento de ausentes (moda) |
| `notebooks/02_agrupamento.ipynb` | K-means e hierárquico (Ward), silhueta, cotovelo, perfil dos grupos |
| `notebooks/03_regras_associacao.ipynb` | Transformação em itens, Apriori, regras com suporte, confiança e lift |
| `relatorio/relatorio_final.pdf` | Trabalho escrito |
| `apresentacao/apresentacao.pptx`, `apresentacao/apresentacao.pdf` | Slides da apresentação (PPTX e PDF) |
| `comparar_bases.py`, `comparacao_bases.md` | Comparação inicial entre PNS 2019 e PeNSE 2019, usada na escolha da base |

## Como reproduzir

1. Instale as dependências, com Python 3.12:

   ```bash
   pip install -r requirements.txt
   ```

2. Baixe `Dados.zip` em https://ftp.ibge.gov.br/pense/2019/microdados/ e descompacte dentro de `dados/pense2019/`:

   ```bash
   unzip Dados.zip -d dados/pense2019
   ```

   O arquivo usado é `dados/pense2019/Dados/CSV/PENSE2019_MICRODADOS.csv`. A pasta `dados/` (cerca de 700 MB) não está no repositório por causa do tamanho.

3. Rode os notebooks em ordem, a partir da pasta `notebooks/`. O notebook 1 gera `dados/pense_13a17_preprocessado.csv`, que os notebooks 2 e 3 usam.

O dicionário de variáveis está em `Documentacao.zip`, no mesmo endereço do IBGE.
