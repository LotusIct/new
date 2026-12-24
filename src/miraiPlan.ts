export const solutions = [
  { id:'conhecimento', title:'IA para conhecimento', line:'Assistentes e busca contextual', description:'Estruture projetos de assistência à leitura, busca e organização de informação, com fontes controladas e revisão humana.', inputs:'Documentos autorizados, regras de acesso e exemplos de perguntas.', deliverables:'Definição de escopo, protótipo de busca e critérios de qualidade de respostas.', validation:'Relevância das fontes, precisão em exemplos revisados e comportamento quando não houver evidência.', boundary:'Não presume que respostas geradas estejam corretas ou que o sistema tenha acesso a informações internas.' },
  { id:'automacao', title:'IA para automação', line:'Fluxos assistidos e triagem', description:'Planeje soluções para classificação, triagem e apoio à execução de processos, mantendo decisões relevantes sob supervisão.', inputs:'Mapas de processo, categorias autorizadas e exemplos fictícios ou anonimizados.', deliverables:'Mapa do fluxo, regras de revisão, protótipo e plano de avaliação.', validation:'Aderência às regras, encaminhamento de exceções e critérios de revisão humana.', boundary:'Não automatiza decisões sensíveis sem validação e autorização específicas.' },
  { id:'analise', title:'IA para análise', line:'Dados e apoio à decisão', description:'Estruture projetos para explorar padrões, organizar indicadores e avaliar hipóteses com dados adequados.', inputs:'Definições de indicadores, fontes autorizadas e contexto de negócio.', deliverables:'Questões analíticas, desenho de validação e interface de exploração demonstrativa.', validation:'Qualidade dos dados, comparação com referências e comunicação das incertezas.', boundary:'Não promete previsões corretas, ganhos financeiros ou resultados mensurados sem validação.' },
  { id:'visao', title:'IA para visão computacional', line:'Análise visual de processos', description:'Planeje aplicações de análise visual não biométrica, como organização de imagens e inspeção assistida de materiais.', inputs:'Imagens autorizadas, condições de observação e exemplos de categorias.', deliverables:'Definição de classes, protótipo visual e critérios de revisão.', validation:'Avaliação em condições representativas, erros por categoria e encaminhamento de casos incertos.', boundary:'Não inclui reconhecimento biométrico, vigilância de pessoas ou decisão crítica automatizada.' },
] as const;
export type Goal = typeof solutions[number]['id'];
export type DataState = 'mapeamento' | 'parcial' | 'organizado';
export type Risk = 'controlado' | 'elevado';
export type Scope = 'piloto' | 'integracao';
export type PlanInput = { goal: Goal; data: DataState; risk: Risk; scope: Scope };
export const defaults: PlanInput = {goal:'conhecimento',data:'mapeamento',risk:'controlado',scope:'piloto'};

export function createPlan(input: PlanInput) {
  const solution=solutions.find(item=>item.id===input.goal);
  if(!solution) throw new Error('Objetivo inválido');
  const stage=input.data==='mapeamento'?'Descoberta e levantamento':input.data==='parcial'?'Preparação e protótipo':'Protótipo e validação controlada';
  const dataTask={
    mapeamento:'Identificar fontes autorizadas, restrições e critérios de disponibilidade.',
    parcial:'Organizar os dados disponíveis e registrar lacunas antes da avaliação.',
    organizado:'Confirmar aprovação, qualidade e representatividade dos dados selecionados.',
  }[input.data];
  const governance=input.risk==='elevado'
    ?'Revisão humana obrigatória e avaliação de riscos antes de qualquer integração.'
    :'Definir responsáveis, limites da automação e tratamento de exceções.';
  const scopeTask=input.scope==='integracao'
    ?'Mapear integrações, permissões, ambientes de teste e reversão; implementação depende de validação.'
    :'Delimitar um piloto com dados fictícios ou autorizados, sem conexão a sistemas reais.';
  return { title:solution.title, stage, dataTask, governance, scopeTask, validation:solution.validation };
}

export function makeBrief(input: PlanInput) {
  const plan=createPlan(input);
  return ['MIRAI IA — BRIEFING CONCEITUAL','Simulação local determinística. Não é recomendação automática de um modelo, cotação ou proposta comercial enviada.',
    '',`Solução: ${plan.title}`,`Etapa sugerida: ${plan.stage}`,`Dados: ${plan.dataTask}`,`Governança: ${plan.governance}`,
    `Escopo: ${plan.scopeTask}`,`Critérios de validação: ${plan.validation}`,'','Nenhum dado foi enviado. Revisão técnica e definição de escopo são necessárias.'].join('\n');
}
