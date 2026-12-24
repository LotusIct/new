import test from 'node:test';
import assert from 'node:assert/strict';
import { createPlan, defaults, makeBrief, solutions } from '../src/miraiPlan.ts';

test('all valid choices return deterministic structured plans', () => {
  for (const {id:goal} of solutions) {
    for (const data of ['mapeamento','parcial','organizado']) {
      for (const risk of ['controlado','elevado']) {
        for (const scope of ['piloto','integracao']) {
          const input={goal,data,risk,scope};
          const plan=createPlan(input);
          assert.deepEqual(plan,createPlan(input));
          for (const value of Object.values(plan)) assert.equal(typeof value,'string');
          assert.equal(plan.title,solutions.find(s=>s.id===goal).title);
        }
      }
    }
  }
});
test('data readiness, impact and scope change explicit rules', () => {
  const baseline=createPlan(defaults);
  const changed=createPlan({...defaults,data:'organizado',risk:'elevado',scope:'integracao'});
  assert.equal(baseline.stage,'Descoberta e levantamento');
  assert.equal(changed.stage,'Protótipo e validação controlada');
  assert.match(changed.governance,/Revisão humana obrigatória/);
  assert.match(changed.scopeTask,/reversão/);
  assert.notEqual(changed.dataTask,baseline.dataTask);
});
test('brief identifies local simulation with no commercial send', () => {
  const text=makeBrief({...defaults,goal:'visao'});
  assert.match(text,/Simulação local determinística/);
  assert.match(text,/IA para visão computacional/);
  assert.match(text,/Nenhum dado foi enviado/);
});
