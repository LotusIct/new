# Mirai IA

Site institucional da identidade Mirai IA, com proposta de atuação exclusivamente focada em projetos e soluções de inteligência artificial. A reformulação preserva o repositório, o histórico e o endereço de publicação; não representa alteração de entidade jurídica.

## Experiência

Aplicação React 19, TypeScript, Vite 7 e React Router. Rotas por hash funcionam em hospedagem estática, sem redirecionamento de servidor.

- `/#/`: apresentação institucional.
- `/#/solucoes` e quatro rotas de detalhe: conhecimento, automação, análise e visão computacional.
- `/#/casos` e quatro rotas de cenário fictício: documentos, solicitações, demanda e inspeção visual.
- `/#/metodologia`: etapas de projeto, avaliação e governança.
- `/#/simulador`: briefing calculado por regras locais, com download de texto.
- `/#/sobre`: posicionamento e escopo.
- `/#/blog`: acesso ao blog editorial existente em endereço separado.
- Rotas desconhecidas oferecem recuperação para início e soluções.

Os exemplos não são clientes, projetos realizados, métricas aferidas ou sistemas em operação. O simulador não executa modelos de IA, não coleta dados pessoais, não transmite informações, não faz cotações nem envia briefing. Sua lógica determinística está em `src/miraiPlan.ts`.

## Executar

Node.js 22.12+ ou 24:

```bash
npm ci
npm run dev
```

## Verificar

```bash
npm test
npm run lint
npm run build
npm run preview
```

Os testes unitários exercitam as 48 combinações do simulador, regras de dados/impacto/escopo e conteúdo do briefing gerado localmente.

## Publicação

Use **npm run build** e diretório de saída `dist/`. O Vite não copia a pasta pública histórica, imagens, vídeos ou fontes. A entrada TypeScript compila somente a aplicação atual e suas dependências; páginas anteriores são preservadas no Git, mas não entram na publicação. Isso resolve erros anteriores de importações e tipos em componentes legados sem reescrever seu histórico.

Não há integração de backend, pagamento, autenticação, modelo de IA, serviço externo de contato ou variável de ambiente obrigatória. O blog existente continua independente, acessado somente por link explícito.

Teste de navegação opcional, com `npm run preview` em execução:

```bash
python -m pip install playwright
python -m playwright install chromium
python tests/smoke.py
```

O teste visita as 15 rotas, valida navegação direta, histórico, alteração de parâmetros e download local, acessibilidade por teclado e larguras de tela. Opcionalmente defina `BASE_URL` ou `CHROMIUM_PATH`.
