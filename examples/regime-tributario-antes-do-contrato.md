# Regime tributário antes do contrato: Simples, MEI ou outro?

Preço fechado sem conferir o regime tributário do fornecedor é margem calculada no escuro. Simples Nacional, MEI e lucro presumido/real mudam crédito, retenção e o custo real da compra — e o regime muda ao longo do tempo.

## Checklist de conferência

1. **Consulte a ficha** `https://consulta-cnpj-ia.com.br/cnpj/<14 dígitos>` e anote regime, situação cadastral e competência da base.
2. **Compare com a proposta**: o fornecedor se apresenta como Simples, mas a ficha mostra outro regime? Pergunte antes de assinar, não depois da primeira nota.
3. **Olhe o histórico entre competências** quando o contrato for longo: troca recente de regime pode ser crescimento — ou desenquadramento.
4. **Automatize a revisão**: via API (`GET https://consulta-cnpj-ia.com.br/v1/cnpj/<cnpj>`) ou MCP (`https://consulta-cnpj-ia.com.br/mcp`), com a sua chave, a conferência entra no cadastro em vez de depender de memória.
5. **Registre a evidência**: link da ficha + competência junto do cadastro do fornecedor.

## Limites honestos

- Fonte: dados abertos oficiais da Receita Federal, competência novembro/2026. Para atos relevantes, confirme na fonte oficial.
- Regime na ficha é o dado cadastral organizado; enquadramento e crédito são decisão do contador.
- Plano Free: R$ 0, 100 créditos/mês, sem cartão. Profissional: R$ 99,90/mês com 30.000 consultas. Erro não cobra crédito.

Documentação: https://consulta-cnpj-ia.com.br/documentacao
Guia para agentes de IA: https://consulta-cnpj-ia.com.br/llms.txt

— Fernando Olm de Lima, fundador da CodeCrew
