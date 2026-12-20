# Consulta CNPJ IA — exemplos de MCP e API

Exemplos públicos e seguros para integrar **dados de empresas brasileiras**
ao seu assistente de IA ou sistema, usando a
[Consulta CNPJ IA](https://consulta-cnpj-ia.com.br/): ficha de CNPJ, quadro
societário (QSA), regime tributário, histórico e indicadores, via **API REST**
e **MCP** (Model Context Protocol).

> Este repositório é documentação e exemplos fictícios (MIT). Não contém o
> código do produto, base de dados nem dados de clientes.

## Para quem é

- Quem precisa consultar CNPJ com IA (ChatGPT, Claude, Gemini e outros
  assistentes compatíveis com MCP) sem copiar e colar de site em site.
- Times que enriquecem CRM, fazem due diligence inicial ou montam listas de
  empresas com critério (CNAE, UF, porte, regime).
- Desenvolvedores que querem uma API de CNPJ brasileira simples de plugar.

## Início rápido

1. Crie sua conta e chave na página oficial:
   https://consulta-cnpj-ia.com.br/ (há plano Free; limites e preços
   vigentes estão na página oficial, que é a fonte canônica).
2. Conecte seu assistente seguindo o guia oficial para assistentes de IA:
   https://consulta-cnpj-ia.com.br/llms.txt
3. Guarde a chave em variável de ambiente — nunca no código:

```bash
export CONSULTA_CNPJ_API_KEY="SUA_CHAVE_AQUI"
```

4. Teste os prompts de [`examples/prompts.md`](examples/prompts.md) e o
   validador de formato em
   [`examples/validar_cnpj.py`](examples/validar_cnpj.py).

## Exemplos neste repo

- [`examples/prompts.md`](examples/prompts.md) — prompts prontos: consultar
  uma empresa, comparar duas, montar lista por CNAE/UF, due diligence
  inicial e enriquecer um cadastro.
- [`examples/validar_cnpj.py`](examples/validar_cnpj.py) — validação local
  de formato/dígitos verificadores antes de gastar crédito de consulta.
- [`examples/fluxo-due-diligence.md`](examples/fluxo-due-diligence.md) —
  roteiro de checagem inicial com limites claros do que a consulta prova e
  do que não prova.
- [`docs/seguranca-e-limites.md`](docs/seguranca-e-limites.md)

## Boas práticas

- Valide o formato do CNPJ localmente antes de consultar.
- Trate resultado como **dado cadastral de fonte pública**, não como
  recomendação comercial, de crédito ou jurídica.
- Não exponha a chave em repositório, print ou prompt compartilhado.
- Respeite os limites do seu plano e os termos do serviço.

## Ecossistema

Índice CodeCrew: https://github.com/FernandoOlm/codecrew-solucoes-ia-mcp-api ·
Contato: atendimento@codecrew.com.br
