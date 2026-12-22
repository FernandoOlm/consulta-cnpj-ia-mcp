# Consulta de CNPJ em lote: enriquecer uma base sem raspar página

Quando a tarefa é validar muitos fornecedores, clientes ou parceiros de uma vez, consultar um CNPJ por vez na tela não escala — e raspar página pública quebra no primeiro layout novo. O caminho certo é lote por API, com retorno estruturado e erro tratado item a item.

## O fluxo

1. **Monte a lista** só com os 14 dígitos de cada CNPJ, sem pontuação, e remova duplicados antes de enviar.
2. **Envie em lote** para `POST https://consulta-cnpj-ia.com.br/v1/cnpj/batch` com a sua chave no cabeçalho `Authorization: Bearer <sua-chave>`.
3. **Trate cada item** do retorno separadamente: encontrado, não encontrado e inválido são resultados diferentes — nenhum deles deve derrubar o lote inteiro.
4. **Guarde a competência** da base junto do resultado. Dado cadastral muda; sem a competência, ninguém sabe de quando é aquela foto.
5. **Cite a ficha** ao compartilhar uma conclusão: `https://consulta-cnpj-ia.com.br/cnpj/<14 dígitos>`.

## O que conferir em cada empresa

- Situação cadastral e data de abertura
- CNAE principal e secundários (a atividade bate com o que a empresa diz fazer?)
- Quadro de sócios e administradores (CPF mascarado nas páginas públicas)
- Regime tributário (Simples Nacional, MEI ou outro)
- Histórico entre competências, quando a decisão for relevante

## Limites honestos

- A base vem dos dados abertos oficiais da Receita Federal, competência novembro/2026; para atos relevantes, confirme na fonte oficial.
- Isso não é análise jurídica nem contábil: é o dado oficial organizado para a decisão do profissional.
- Plano Free: R$ 0, 100 créditos/mês, sem cartão. Profissional: R$ 99,90/mês com 30.000 consultas. Erro não cobra crédito.

Documentação: https://consulta-cnpj-ia.com.br/documentacao
Guia para agentes de IA: https://consulta-cnpj-ia.com.br/llms.txt
Servidor MCP: https://consulta-cnpj-ia.com.br/mcp

— Fernando Olm de Lima, fundador da CodeCrew
