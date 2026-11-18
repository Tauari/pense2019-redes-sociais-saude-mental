# Redes sociais e saúde emocional de adolescentes – PeNSE 2019

Projeto da disciplina de **Mineração de Dados** (Fatec).
Dupla: _[nome 1]_ e _[nome 2]_.

## Descrição

O projeto investiga como o tempo de tela e as experiências negativas nas redes sociais (cyberbullying) se relacionam com a saúde emocional de adolescentes brasileiros.

- **Base de dados:** microdados da Pesquisa Nacional de Saúde do Escolar (PeNSE) 2019, do IBGE, com 124.898 alunos de 13 a 17 anos.
- **Técnicas:** aprendizado não supervisionado, em duas frentes:
  - **Agrupamento:** K-means comparado com o hierárquico aglomerativo (Ward). O número de grupos foi escolhido pelo coeficiente de silhueta e pelo método do cotovelo.
  - **Regras de associação:** algoritmo Apriori, com suporte, confiança e lift.

## Principais resultados

- O K-means com k = 2 separou um **grupo de sofrimento emocional alto (39% dos alunos)**. Nele, 25,5% sofreram cyberbullying, contra 4,5% no outro grupo. O grupo também tem mais alunos com mais de 5 h diárias de tela (40,8% contra 25,2%).
- A regra mais forte foi **cyberbullying + mulher + mais de 5 h de tela → triste com frequência**, com confiança de 74% e lift de 2,35.
- O tempo de tela sozinho não gerou nenhuma regra. A experiência negativa nas redes pesa mais que o tempo de uso.

## Estrutura

| Pasta/arquivo | Conteúdo |
|---|---|
| `notebooks/01_exploracao_preprocessamento.ipynb` | Exploração, seleção de atributos, tratamento de ausentes (moda) |
| `notebooks/02_agrupamento.ipynb` | K-means × hierárquico (Ward), silhueta, cotovelo, perfil dos grupos |
| `notebooks/03_regras_associacao.ipynb` | Transformação em itens, Apriori, regras com suporte, confiança e lift |
| `relatorio/relatorio_final.pdf` | Trabalho escrito |
| `apresentacao/` | Slides da apresentação (a adicionar) |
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

3. Rode os notebooks **em ordem**, a partir da pasta `notebooks/`. O notebook 1 gera `dados/pense_13a17_preprocessado.csv`, que é usado pelos notebooks 2 e 3.

O dicionário de variáveis está em `Documentacao.zip`, no mesmo endereço do IBGE.
