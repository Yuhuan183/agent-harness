# Attribution — doc-drift

**Upstream**: google/elephant-goldfish-model, `skills/egm-drift-report/SKILL.md`
at commit `2718d152bacfe5ca7ae0f271b5585017f7709d09` (read 2026-12-15):
https://github.com/google/elephant-goldfish-model/blob/2718d152bacfe5ca7ae0f271b5585017f7709d09/skills/egm-drift-report/SKILL.md
Licence: Apache-2.0. The upstream states that it is not an officially supported
Google product.

**What was taken**: concepts only, rewritten in this repository's words. A
difference needs a citation on both sides. Each difference gets one of three
classifications, a priority with a reason, and one proposed action. The run
reports and never edits.

**What was changed**:

- One document per run, not a whole folder. A pilot on 2026-12-15 checked five
  architecture documents in one run for about 280,000 tokens and 24 minutes.
- No coverage clause. Upstream reports any logic that no document mentions.
  In the pilot that clause produced the only findings that were not
  document-versus-code errors.
- The report goes in the reply, not in a dated file in the working directory.
- The "prompt the user to add missing links" step is dropped.

**Dispositions** (upstream rule, then what this skill does with it):

- Read the document and list its claims: 採用.
- Locate the source by path or search: 採用.
- Read the current code: 採用.
- Report only the differences: 採用.
- Cite both sides: 採用.
- The four kinds of drift and the three classifications: 改造後採用, as three
  kinds with new names and new definitions.
- Classify, prioritize with a reason, propose one action: 採用.
- Process files one at a time: 改造後採用, as one document per run.
- Write a dated report file: 不採用.
- Report logic that no document mentions: 不採用.

**Checked**: the pilot run on `docs/architecture/` found 13 differences, and
none were false. Twelve held and were fixed on 2026-12-15. The thirteenth, a
coverage gap, was left as is: the skill that runs the upstream recheck scripts
already names them. One run of this skill's text on an older copy of
`architecture.md` found the authority-rule drift and edited nothing. It used
about 170,000 tokens. The upstream file was read whole. **Not checked**: the
other upstream skills.

## Second source: the reader test

`references/reader-test.md` adapts `agents/comprehension.md` from the same
upstream at the same commit:
https://github.com/google/elephant-goldfish-model/blob/2718d152bacfe5ca7ae0f271b5585017f7709d09/agents/comprehension.md

**What was taken** (adapted, in new words): four points.

- The reader writes back the document before it judges it.
- A section that the reader cannot write back is a Blocker.
- A write-back that differs from the intent is a finding.
- Findings use Blocker, Major, and Nit.

**What was changed**: the brief names the audience, so the reader skips
vocabulary that the audience already knows. The route and the model are fixed.
The upstream brainstorm mode is dropped. The test runs only when other people
or agents will work from the document.

**Checked**: a run with the audience line on an older copy of
`dispatch-lifecycle.md` found 7 of 8 known issues. **Not checked**: a side-by-side
wording comparison beyond the four points above.

## Upstream licence notice

Copyright 2026 Google LLC

Licensed under the Apache License, Version 2.0 (the "License"); you may not
use this file except in compliance with the License. You may obtain a copy of
the License at https://www.apache.org/licenses/LICENSE-2.0

Unless required by applicable law or agreed to in writing, software
distributed under the License is distributed on an "AS IS" BASIS, WITHOUT
WARRANTIES OR CONDITIONS OF ANY KIND, either express or implied. See the
License for the specific language governing permissions and limitations under
the License.
