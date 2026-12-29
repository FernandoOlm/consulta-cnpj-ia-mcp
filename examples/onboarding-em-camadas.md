# Onboarding de empresa em camadas: rápido sem ser raso

Exemplo original do Consulta CNPJ IA, com fluxo fictício. Nenhum dado real de cliente.

Validar empresa nova não precisa ser tudo ou nada. Em camadas, cada etapa só pede o que a anterior não resolveu:

## Camada 1 — identidade (segundos)

- CNPJ válido no formato e no dígito verificador.
- Razão social, nome fantasia e situação cadastral conferem com o que foi declarado.
- Matriz/filial e endereço coerentes com a operação.

## Camada 2 — coerência (minutos)

- CNAE principal e secundários compatíveis com a atividade declarada.
- Porte e natureza jurídica plausíveis para o volume pretendido — sem tratar porte como faturamento.
- Data de abertura e histórico: empresa recém-aberta pede limite menor, não recusa automática.

## Camada 3 — risco (só quando o valor pede)

- Quadro de sócios e rede de empresas relacionadas.
- Mudanças recentes no histórico de competências: endereço, CNAE ou sócios trocados às vésperas merecem pergunta, não acusação.
- Conferência na fonte oficial para o ato relevante.

## Regra de ouro

Cada camada registra fonte, competência da base e quem aprovou. Decisão sem rastro vira discussão depois; decisão com rastro vira processo.

Ficha, API e MCP: https://consulta-cnpj-ia.com.br — Free de 100 créditos/mês. Documentação: https://consulta-cnpj-ia.com.br/documentacao

— Fernando Olm de Lima, fundador da CodeCrew
