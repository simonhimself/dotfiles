import assert from 'node:assert/strict';
import { readFileSync } from 'node:fs';

const configDir = new URL('../.config/opencode/', import.meta.url);
const { agents } = JSON.parse(readFileSync(new URL('opencode.json', configDir), 'utf8'));
const workerIds = ['worker-low', 'worker', 'worker-high'];
const workerPrompt = '{file:prompts/worker.md}';

assert.ok(readFileSync(new URL('prompts/worker.md', configDir), 'utf8').trim());
for (const id of workerIds) {
  assert.equal(agents[id].mode, 'subagent', `${id}: mode`);
  assert.equal(agents[id].system, workerPrompt, `${id}: shared prompt`);
  assert.deepEqual(agents[id].permissions, agents.worker.permissions, `${id}: worker permissions`);
}
assert.equal(agents.orchestrator.mode, 'primary');
assert.equal(agents.orchestrator.system, '{file:prompts/orchestrator.md}');
assert.deepEqual(
  agents.orchestrator.permissions.filter(rule => rule.action === 'subagent'),
  [
    { action: 'subagent', resource: '*', effect: 'deny' },
    ...['worker', 'worker-low', 'worker-high'].map(resource => ({ action: 'subagent', resource, effect: 'allow' })),
  ],
);
console.log('OpenCode profiles: shared worker prompt, permissions and orchestrator allowlist agree.');
