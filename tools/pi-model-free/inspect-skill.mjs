// SPDX-License-Identifier: Apache-2.0
// A deliberately small, read-only entry to the upstream Pi skill loader.
// No model session, installation, network operation or global skill discovery.
import { readFileSync, lstatSync, realpathSync } from 'node:fs';
import { basename, dirname, isAbsolute, relative, resolve, sep } from 'node:path';
import { createHash } from 'node:crypto';
import { loadSkills, formatSkillsForPrompt } from '@earendil-works/pi-coding-agent';

const digest = bytes => createHash('sha256').update(bytes).digest('hex');
function requireCondition(ok, code) { if (!ok) throw new Error(code); }

try {
  const args = process.argv.slice(2);
  requireCondition(args.length === 2, 'USAGE: node inspect-skill.mjs <relative-skill-path> <sha256>');
  const [input, expected] = args;
  requireCondition(/^[a-f0-9]{64}$/.test(expected), 'INVALID_DIGEST');
  requireCondition(!isAbsolute(input) && !input.includes('\\') && !input.includes('\0') && input.split('/').every(x=>x && x!=='.' && x!=='..'), 'INVALID_RELATIVE_PATH');
  const root = realpathSync(process.cwd()), file = resolve(root, input);
  const rel = relative(root,file);
  requireCondition(rel && !rel.startsWith('..'+sep) && !isAbsolute(rel) && basename(file)==='SKILL.md', 'INVALID_SKILL_PATH');
  // No symlink traversal, including parent components. The expected digest is a
  // provenance pin chosen independently, not supplied by an untrusted skill.
  let cursor = root;
  for (const part of rel.split(sep)) {
    cursor=resolve(cursor,part);
    requireCondition(!lstatSync(cursor).isSymbolicLink(), 'SYMLINK_REJECTED');
  }
  const stat=lstatSync(file);
  requireCondition(stat.isFile() && realpathSync(file)===file, 'NOT_REGULAR_FIXED_FILE');
  requireCondition(stat.size <= 256*1024, 'SKILL_SIZE_LIMIT');
  const before = readFileSync(file);
  requireCondition(before.length <= 256*1024, 'SKILL_SIZE_LIMIT');
  requireCondition(digest(before)===expected, 'SOURCE_DIGEST_MISMATCH');
  const result = loadSkills({cwd:root,agentDir:root,skillPaths:[file],includeDefaults:false});
  requireCondition(result.diagnostics.length===0 && result.skills.length===1, 'UPSTREAM_DIAGNOSTIC_OR_CARDINALITY');
  const skill=result.skills[0];
  requireCondition(skill.filePath===file && skill.name===basename(dirname(file)), 'SKILL_IDENTITY_MISMATCH');
  requireCondition(digest(readFileSync(file))===expected, 'SOURCE_CHANGED');
  const enabled=!skill.disableModelInvocation;
  const prompt=formatSkillsForPrompt([skill],'indirect');
  requireCondition(enabled || prompt==='', 'AUTO_DISCLOSURE_POLICY_MISMATCH');
  console.log(JSON.stringify({status:'OK',name:skill.name,description:skill.description,relative_path:rel.split(sep).join('/'),sha256:expected,auto_discoverable:enabled,metadata_prompt:prompt}));
} catch (e) {
  // Fail closed rather than printing any skill content on a rejected input.
  console.error(JSON.stringify({status:'HOLD',error:e?.code || String(e?.message || 'UNKNOWN')}));
  process.exitCode=2;
}
