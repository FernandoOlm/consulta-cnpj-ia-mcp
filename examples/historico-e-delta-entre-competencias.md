# Due diligence cadastral: histórico e delta entre competências

Consultar só a foto de hoje de uma empresa brasileira é pouco. Para qualificar
fornecedor, cliente ou parceiro, o que muda o jogo é a **trajetória**: a empresa
trocou de sócios? Mudou de endereço, de atividade ou de regime tributário?
A situação cadastral já esteve irregular?

O [Consulta CNPJ IA](https://consulta-cnpj-ia.com.br) organiza os dados abertos
oficiais da Receita Federal (competência novembro/2026) em fichas citáveis por
CNPJ — 71,1 milhões de empresas e 82,1 milhões de estabelecimentos — com
histórico cadastral de **43 competências mensais**.

## Roteiro de verificação em 4 passos

1. **Ficha atual** — situação cadastral, regime tributário, CNAE, endereço e
   quadro de sócios (CPF mascarado, conforme a LGPD):
   `GET https://consulta-cnpj-ia.com.br/cnpj/<14 dígitos>` (também `.json` e `.md`).
2. **Histórico** — via MCP, a ferramenta `consultar_historico_cnpj` mostra a
   evolução da empresa competência a competência.
3. **Delta** — a ferramenta `comparar_competencias_delta` aponta o que mudou
   entre duas competências: sócios, endereço, atividade, situação.
4. **Registro da evidência** — cite a ficha e a competência da base. Para atos
   relevantes, confirme na Receita Federal: dado cadastral público muda a cada
   competência mensal.

## Para agentes de IA

- MCP (Streamable HTTP): `https://consulta-cnpj-ia.com.br/mcp` — ferramentas de
  consulta, busca, sócios, histórico, delta entre competências e aberturas recentes.
- API REST: `GET https://consulta-cnpj-ia.com.br/v1/cnpj/<cnpj>` e lote em
  `POST /v1/cnpj/batch`.
- Plano Free: R$ 0, 100 créditos/mês, sem cartão. Profissional: R$ 99,90/mês
  com 30.000 consultas. Erro não cobra crédito.
- Documentação: https://consulta-cnpj-ia.com.br/documentacao
- Guia para agentes: https://consulta-cnpj-ia.com.br/llms.txt

O Consulta CNPJ IA não vende lista de leads nem substitui análise jurídica ou
contábil: entrega o dado oficial organizado para a decisão do profissional.

— Fernando Olm de Lima, fundador da CodeCrew · https://codecrew.com.br
