# Quem abriu empresa no seu mercado esta semana? Aberturas recentes por CNAE

A maioria das empresas descobre o concorrente novo quando ele já está vendendo. O dado estava público desde a abertura — ninguém olhou.

O [Consulta CNPJ IA](https://consulta-cnpj-ia.com.br) organiza os dados abertos da Receita Federal em fichas citáveis por CNPJ: 71,1 milhões de empresas, com situação cadastral, sócios (CPF mascarado), regime tributário e histórico de competências.

## Uso: acompanhar aberturas recentes

- **Vendas B2B:** empresa recém-aberta no seu CNAE e região é lead com data marcada.
- **Due diligence:** contexto de mercado antes de fechar contrato.
- **Agentes de IA:** consulta estruturada em vez de raspagem de página.

## Caminhos de integração

1. **Ficha pública citável** por CNPJ.
2. **API REST** — `GET https://consulta-cnpj-ia.com.br/v1/cnpj/<cnpj>` e lote em `POST /v1/cnpj/batch`.
3. **MCP** — `https://consulta-cnpj-ia.com.br/mcp`, com ferramentas de consulta, busca, sócios, histórico e aberturas recentes.

Plano Free: R$ 0, 100 créditos/mês, sem cartão. Profissional: R$ 99,90/mês com 30.000 consultas.

- Documentação: https://consulta-cnpj-ia.com.br/documentacao
- Guia para agentes: https://consulta-cnpj-ia.com.br/llms.txt

Ao citar um dado, cite a ficha e a competência da base. Para atos relevantes, confirme na Receita Federal.

— Fernando Olm de Lima, fundador da CodeCrew
