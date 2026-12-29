"""Resident contracts and skills: Claude, Codex bundle, doc budgets."""
from support import *  # noqa: F401,F403


# Each provider's always-loaded contract. One source for the two tests that
# budget it: the per-document ceiling and the resident-layer total (contract
# plus skill metadata), which must not be able to drift apart.
#
# `words` is the outer ratchet. The three density figures beside it are what a
# rewrite actually has to answer to, and they derive from the 2026-08-04
# measurement of these same two files plus margin - a change of units, not a
# tightening. Their definitions and the reasoning are in `support.py`.
ContractBudget = namedtuple(
    "ContractBudget", "path words rules bytes_per_rule filler_floor filler_cap")
RESIDENT_CONTRACT_BUDGETS = {
    # measured 2026-08-04: 413 words, 14 rules, 203.6 bytes/rule, 0.209 filler
    #
    # +25 (2026-09-14): the coverage rule - ask once how much of a set to
    # inspect, and take every item unasked before anything irreversible. It
    # cannot live in a skill: the failure it prevents is sampling that has
    # already happened by the time anything would load one, and the question
    # has to be asked before the work starts rather than while reporting it.
    # Raised on the criterion this file's own doc sets for raising: all three
    # density figures stay inside their caps and bytes-per-rule *improves*
    # (220.3 -> 217.7 against a 225 cap, rules 16/16, filler 0.232 of 0.25), so
    # the words bought another obligation rather than a longer sentence.
    # Displacement was tried first and rejected: the only rules with slack are
    # the delegation and rtk clauses, and both lose their subject at this size -
    # the 540/540 defect `c143b72` fixed. 545 rather than 531 because a ceiling
    # with zero headroom is what forced that defect.
    #
    # 545 -> 533 (2026-12-29): the user dropped the "ask once" half of that
    # rule, so the words it bought go back. Measured 522 + ~2%.
    "claude": ContractBudget(".claude/CLAUDE.contract.md", 533, 16, 225, 0.15, 0.25),
    # +10 (2026-08-03): the rtk clause gained the "a rewritten command may
    # report 0 matches without running" rule, and fitting it into 540 cost the
    # sentence its subject — "Authorization, approvals, and sandboxing ... may
    # substitute another program", which inverts the one guarantee that clause
    # exists to make. Ten words is what a grammatical subject costs here. The
    # file landed at exactly 540/540 before this, which is the state that
    # forced the bad compression; leaving a ceiling with zero headroom is how a
    # budget starts buying wrong sentences instead of short ones.
    #
    # measured 2026-08-04: 546 words, 24 rules, 158.7 bytes/rule, 0.212 filler
    #
    # +42 (2026-08-19): the deliverable-path clause, from a reported incident.
    # A file was handed back as `…/scratchpad/shots/light_band_cmp.png`, which
    # the user could not open, and the agent then copied it into ~/Downloads
    # uninvited. Neither half is derivable: nothing in either contract or host
    # prompt says how to write a path in a report, and the general authority
    # sentence this file already carries did not stop the copy - a general rule
    # that was present and did not fire is the evidence for a specific one. The
    # Claude twin states the same thing as a concrete prohibition rather than as
    # approval language, because `test_claude_md_does_not_restate_the_harness_
    # system_prompt` bans the latter on that side.
    #
    # The raise is wider than the clause on purpose. The file sat at 548/550,
    # which is the 540/540 state the note above describes - the one that forced
    # a clause to lose its grammatical subject. Measured 581 and set to 592, so
    # the next edit here has room to be right rather than short.
    #
    # 592 -> 599 the next day, and it is a correction rather than a refill: 581
    # measured a clause that was missing half its rule. The Claude twin said to
    # leave the file where it was written *and* to say so and ask when that place
    # is temporary; this side stated only the prohibition, so a Codex session was
    # told not to copy and never told what to do instead. Restoring the second
    # half measures 587. A rule slot was returned in the same pass by merging
    # "Direct execution is the default" with the sentence naming what the main
    # task owns - one thought, and the Claude twin already writes it as one
    # sentence - so rules went 25 -> 24 while words went up.
    #
    # 599 -> 621 on 2026-08-19, and this one is new content rather than a
    # correction: the language clause now routes by reader - user-facing prose
    # answers to `readable-zh-tw`'s standard, agent-facing text stays terse - and
    # a separate rule forbids the filler both were carrying. Distilled from that
    # skill's own pattern list, category four, which is the residue a
    # conversational assistant leaves: flattery, preamble announcing what
    # follows, generic close, hedging stacked two deep. Measured 609.
    #
    # The filler rule is its own bullet, not a third sentence on "lead with the
    # outcome". Two reasons and they agree: it is a prohibition list rather than
    # a shaping principle, and merged it pushed bytes-per-rule to 173.2 against a
    # 175 cap, where any later sentence anywhere in the file would have failed.
    # Split, that reads 166.4. The Claude twin is at 16 of 16 rules afterwards and
    # is deliberately left there - a cap raised for a rule nobody has written yet
    # is a budget granted on an estimate, which the metadata note above already
    # calls out.
    #
    # 621 -> 630 on 2026-08-19 for the layout invariant: prose is the default and
    # a list is for items that can be skipped, not for reasoning. It has to be
    # resident rather than in `readable-zh-tw`, and that is the whole point -
    # replies never load the skill, so a reply-shape rule kept there applies to
    # nothing. Measured 618, and 7 of the words it needed came back from the
    # dispatch bullet, which stated "never brief a subagent to delegate further,
    # and never hand one a task that would require delegation" where the Claude
    # twin says it in one clause; taking the twin's wording is a parity fix that
    # happened to pay for this.
    #
    # Fourth raise in two days (550, 592, 599, 621, 630) and the trajectory is
    # worth seeing rather than reading one note at a time: 592 was a new clause,
    # 599 corrected a measurement of a clause that was missing half its rule, 621
    # was the register split, and this is its last piece. All four are the same
    # body of work - what a user-facing reply owes its reader - landing in
    # instalments because it was decided in instalments. If a fifth arrives for
    # the same subject, the question is not the ceiling but whether the resident
    # layer is the right owner.
    #
    # 630 -> 645 on 2026-08-28, and it is the fifth raise the note above
    # predicted, so it answers that question rather than skipping it: the
    # resident layer is still the right owner, for the reason the layout
    # invariant already gives - replies never load `readable-zh-tw`, so a
    # reply-shape rule kept there applies to nothing. The clause is
    # user-directed: explaining a concept should reach for an ASCII picture,
    # not another paragraph. It joins the layout bullet instead of taking a
    # rule slot, because "which form does this content want" is one thought and
    # the bullet already carries the other two thirds of it. Measured 633; the
    # Claude twin took the same sentence with no raise at all (495 of 520),
    # which is a headroom difference rather than a content one.
    #
    # 2026-09-03: no raise, and the note is here because the file is now at two
    # of its three limits. The language clause cited `readable-zh-tw` for a
    # standard replies never load, so the one rule that has to fire without it -
    # half-width punctuation, one space after each mark - is stated here instead
    # of pointed at. On this side it took the last rule slot rather than joining
    # the language bullet: merged it read 174.88 bytes/rule against a 175 cap,
    # and the filler rule above records what happens next at that margin. Split it
    # reads 168.23. Words 642/645, rules 26/26. The Claude twin merged it (503 of
    # 520, 210.4 of 225) because that side has no rule slot left, which is the
    # same headroom difference the note above describes, mirrored.
}


class ClaudeContractTests(unittest.TestCase):
    def test_claude_md_is_slim_and_outcome_first(self) -> None:
        policy = read(".claude/CLAUDE.contract.md")
        self.assertLessEqual(len(policy.splitlines()), 40)
        for phrase in (
            "Lead with the outcome",
            "preserve dirty worktrees",
            "Direct execution is the default",
            "## Main session only — orchestration",
            "DECISION: <what and why>",
        ):
            self.assertIn(phrase, policy)

    def test_the_coverage_rule_keeps_its_irreversible_half(self) -> None:
        """Sampling is the failure that looks identical to its own success.

        A report that read three of forty files reads exactly like one that read
        forty, so the defect is invisible at review time and only surfaces when
        the unread item was the one that mattered - which this repo has already
        paid for once: `contract-slimming.md` records a 2026-07-31 sampling that
        caused a wrong deletion and shipped it.

        The rule is resident rather than in a skill because the sampling has
        already happened by the time anything would load one. Until 2026-12-29
        it also told the model to ask the user for one of three notches. The
        user dropped that half: none of the 50 question dialogs in the session
        logs since the rule landed on 2026-09-14 offered a notch, and 18 replay
        runs had found no effect to measure. What stays is the half whose miss cannot be undone. The dial
        itself still lives in `evidence-ladder`, for the user to run by hand.
        """
        policy = read(".claude/CLAUDE.contract.md")
        self.assertRegex(
            policy, r"irreversible action, inspect every item, never a sample",
            "a sample must never decide what nobody can undo")

        # And the procedure has to stay reachable: a reference no section names
        # is a file nobody opens.
        skill = read(".agents/skills/evidence-ladder/SKILL.md")
        self.assertIn("references/coverage.md", skill)
        coverage = read_repo(
            "main/.agents/skills/evidence-ladder/references/coverage.md")
        for half in ("push, deploy, publish, send, delete shared data",
                     "counterexample"):
            self.assertIn(half, coverage)

    def test_claude_md_does_not_restate_the_harness_system_prompt(self) -> None:
        """Claude Code already states these; a second copy is not free.

        Anthropic's context-engineering guidance for the Claude 5 generation cut
        most of Claude Code's own system prompt because overlapping directives
        make the model spend reasoning reconciling them, and OpenAI's GPT-5.6
        guidance reports that repeating approval language makes a model ask
        permission for safe, expected actions. Each phrase below is carried by
        the harness prompt in equivalent or stronger form, so this contract must
        not carry it again.

        Note this applies to the Claude Code CLI only: the Codex contract and
        the app prompts face thinner host prompts and keep their own authority
        boundary. A 2026-07-31 audit briefly called that claim false, on the
        strength of one Codex rollout; measuring all 91 put it back, because
        the Codex *subagent* prompt — 47 of the 50 sessions on cli >= 0.145.0 —
        carries none of the autonomy or worktree language the top-level one
        does. See `CodexContractRestatementTests`.

        The Claude side of that audit has no equivalent evidence: Claude Code
        records its system prompt nowhere, so whether a Claude subagent
        receives the phrases banned below is currently unfalsifiable. Treat
        this list as the weaker-evidenced of the two.
        """
        policy = read(".claude/CLAUDE.contract.md")
        for restated in (
            "Infer low-risk ambiguity",
            "different answers materially change the result",
            "require explicit authority",
            "report failed or skipped checks exactly",
            "Do not add speculative features",
        ):
            self.assertNotIn(restated, policy)

    def test_dispatch_reporting_and_leaf_boundary(self) -> None:
        # The resident contract keeps the record names and the leaf boundary;
        # the field-level template lives in baton-dispatch (single source,
        # mirroring the Codex leaf-dispatch pattern).
        policy = read(".claude/CLAUDE.contract.md")
        self.assertIn("[LEAF_DISPATCH]", policy)
        self.assertIn("[LEAF_RESULT]", policy)
        self.assertIn("Never brief a subagent to delegate further", policy)
        self.assertIn("agent-to-agent briefs in precise, concise English", policy)
        skill = read(".claude/skills/baton-dispatch/SKILL.md")
        self.assertIn("dispatch_id=<id>", skill)
        for field in ("task=<label>", "role=<role>", "class=<class>",
                      "request_source=<request_source>", "route=<profile>/<provider>/<model>/<effort>",
                      "ledger=<logged|skipped(reason)>"):
            self.assertIn(field, skill)

    def test_effort_is_capped_at_high(self) -> None:
        for role in ROLES:
            self.assertNotIn("xhigh", frontmatter(f".claude/agents/{role}.md"), role)
        for path in (
            ".claude/skills/provider-routing/SKILL.md",
        ):
            text = read(path)
            for sanctioned in ("no role or bridge call uses xhigh",
                               "Fable at medium\u2013xhigh",
                               "raise effort to xhigh"):
                text = text.replace(sanctioned, "")
            self.assertNotIn("xhigh", text, path)

    def test_claude_md_delegates_detail_to_skills(self) -> None:
        policy = read(".claude/CLAUDE.contract.md")
        for skill in ("baton-dispatch", "provider-routing"):
            self.assertIn(skill, policy)
        # Routing detail and the version gate live in skills / the runtime-guard hook,
        # not inline in the resident contract.
        for moved in (
            "Discovery → Plan → Approval",
            "gpt-5.6-sol",
            "H = Opus",
            "2.1.207",
        ):
            self.assertNotIn(moved, policy)

    def test_baton_dispatch_skill_carries_recon_result_collection(self) -> None:
        skill = read(".claude/skills/baton-dispatch/SKILL.md")
        brief = read(".claude/skills/baton-dispatch/references/briefs-and-stops.md")
        # Progressive disclosure: the contract's cost test answers the common
        # case ("stay in main") on its own, so this skill is loaded only once a
        # dispatch is actually going ahead. A "mandatory before every dispatch"
        # description would both re-state the contract and make a 900-word file
        # resident for decisions that resolve without it.
        baton_meta = frontmatter(".claude/skills/baton-dispatch/SKILL.md")
        self.assertIn("Load once a dispatch is going ahead", baton_meta)
        self.assertNotIn("Mandatory", baton_meta)
        # Cost test: high-tier pinned delegation saves no compute; payoff must beat overhead.
        self.assertIn("## Cost test", skill)
        self.assertIn("delegation saves no compute", skill)
        self.assertIn("clearly exceeds dispatch overhead", read(".claude/CLAUDE.contract.md"))
        self.assertIn("cablate/baton v0.1.1", skill)
        # The provenance sentence used to name a bare short SHA, and this
        # assertion is why it survived: the citation stopped resolving at some
        # rebase, and a test pinning the string kept it in a deployed file where
        # nobody could check it. Version tags are durable anchors; bare short
        # SHAs are not (docs/README.md rule 9). Assert the claim, not the ghost.
        self.assertIn("plus a scope fix", skill)
        self.assertNotRegex(
            skill, r"`[0-9a-f]{7,12}`",
            "a bare short SHA in a deployed file cannot be resolved by whoever "
            "reads it; cite a version, a link, or a content fingerprint")
        self.assertNotIn("pilotfish", skill.lower())
        self.assertIn("hard boundary", skill)
        self.assertNotIn("Discovery → Plan → Approval", skill)
        # A1: orchestrator-side recon result-collection.
        self.assertIn("final response is its deliverable", skill)
        self.assertIn("never relaunch", skill)
        self.assertIn("genuinely new or redirected work", skill)
        # A2: recon facts are unverified inputs.
        self.assertIn("unverified input", skill)
        # A3: uncollected worktree is lost work.
        self.assertIn("lost unless the integration owner harvests", brief)
        self.assertIn("excluded adjacent capabilities", brief)
        self.assertIn("approved boundary crossed", brief)
        self.assertIn("Known one-file fix", brief)
        self.assertIn("Role, task class, and scenario", brief)
        self.assertIn("`review`", brief)
        self.assertIn("semantic-seams", brief)
        self.assertIn("LEAF_DISPATCH", skill)
        self.assertIn("LEAF_RESULT", skill)

    def test_pilotfish_guardrails_are_backend_neutral(self) -> None:
        """Named `..._and_cross_surface` until 2026-09-14, when the second
        surface stopped shipping. Backend-neutrality is the half that survives:
        these guardrails are stated without naming a model or a vendor, and the
        assertions below still fail if a rewrite reintroduces one."""
        skill = read(".claude/skills/baton-dispatch/SKILL.md")
        brief = read(".claude/skills/baton-dispatch/references/briefs-and-stops.md")
        claude = read(".claude/CLAUDE.contract.md")
        triggers = read(
            ".claude/skills/provider-routing/references/verifier-triggers.md"
        )

        for text in (skill, brief):
            self.assertIn("stable one-shot brief", text)
            self.assertIn("independent and the same shape", text)
            self.assertIn("per-item acceptance", text)
        self.assertIn("known root cause and remedy", skill)
        self.assertIn("not a numeric trigger", brief)

        for text in (skill, triggers):
            self.assertIn("smallest coherent integration boundary", text)
            self.assertIn("intermediate evidence", text)
        self.assertIn("cross-language or FFI", triggers)
        self.assertIn("serialization or pre-aggregation", triggers)
        # With one provider every verdict is same-provider, so the security
        # rule has to name what completes the evidence or no route satisfies it.
        security = " ".join(triggers.split())
        self.assertIn("never satisfies a security trigger on its own", security)
        self.assertIn("`security-reviewer` findings", security)
        self.assertIn("executable checks the main session ran", security)
        # Plan anti-churn moved from the resident Claude contract into the
        # mandatory-pre-dispatch baton skill, so the assertion is on the union.
        claude_policy = claude + "\n" + skill
        self.assertIn("substantially unchanged Plan", claude_policy)
        self.assertIn("material revision or new evidence", claude_policy)
        self.assertRegex(claude_policy, r"silently (overrule|overriding)")

    def test_pilotfish_v134_readiness_and_discovery_reach_every_surface(self) -> None:
        """Named `..._are_cross_surface` until 2026-09-14. The upstream controls
        were adopted on both bundles, and the check was that neither side kept a
        control the other lacked. One side remains, so what is still worth
        asserting is that the controls reach every surface that consumes them -
        the dispatch skill, the brief, and the two role files - rather than
        landing in one and being assumed in the rest."""
        claude_dispatch = read(".claude/skills/baton-dispatch/SKILL.md")
        brief = read(".claude/skills/baton-dispatch/references/briefs-and-stops.md")
        claude_plan = read(".claude/agents/plan-verifier.md")
        claude_security = read(".claude/agents/security-reviewer.md")

        for phrase in (
            "program envelope",
            "next executable slice",
            "readiness-unit ID",
            "first readiness review",
            "after two automatic revisions",
            "Blocker",
            "Minimum revision",
            "Acceptance check",
        ):
            self.assertIn(phrase, claude_dispatch)
        for text in (claude_dispatch, brief):
            self.assertIn("temporarily exclusive", text)
            self.assertIn("back-to-back", text)
            self.assertIn("cross-surface synthesis", text)
        self.assertIn("stable readiness-unit ID", claude_plan)
        self.assertIn("READY", claude_plan)
        self.assertIn("with no other text", claude_plan)
        for field in (
            "Blocker:",
            "Evidence:",
            "Minimum revision:",
            "Acceptance check:",
        ):
            self.assertIn(field, claude_plan)
        self.assertIn("security-reviewer", claude_plan)
        self.assertIn("disposition", claude_plan)
        self.assertIn("stable ID", claude_security)
        self.assertIn("affected Plan", claude_security)
        self.assertIn("first readiness review", claude_security)

    def test_verification_is_bounded_by_passes_and_by_state_change(self) -> None:
        # Two independent bounds, because they catch different loops. The pass
        # cap ends a long chain; the unchanged-candidate rule ends a chain that
        # never moves, which a pass cap alone cannot see — five re-runs against
        # identical state are still five passes. Five is calibrated on the
        # local ledger: one target took four verifier dispatches inside 4.5
        # hours on 2026-07-28 and each pass found new defects, so a three-pass
        # cap would have fired on legitimate work.
        #
        # The cap also has to say how it relates to the one-verifier quota, or
        # the two land in the same file as bare numbers over three different
        # units — one per "top-level task", five per "target", and the gate
        # counting per prompt — and a reader can only guess whether five passes
        # are permission to spend the quota five times (2026-08-04 review).
        # The skill states the quota in the contract's unit, top-level task, so
        # the five passes spread across tasks rather than redefining the quota.
        contract = " ".join(read(".claude/CLAUDE.contract.md").split())
        self.assertIn("one outcome `verifier` per top-level task", contract)
        for path in (".claude/skills/baton-dispatch/SKILL.md",):
            text = " ".join(read(path).split())
            self.assertIn("five verification passes", text, path)
            self.assertIn("names what changed since the previous one", text, path)
            self.assertIn("an unchanged candidate is not re-verified", text, path)
            self.assertIn("does not widen the one-verifier quota", text, path)
            self.assertIn("one outcome verifier per top-level task", text, path)
            self.assertIn("counted across top-level tasks", text, path)
            self.assertNotIn("per acceptance claim", text, path)

    def test_provider_routing_owns_model_and_role_policy(self) -> None:
        skill = read(".claude/skills/provider-routing/SKILL.md")
        for phrase in (
            "omit invocation-level `model`",
            "H** = Opus at medium\u2013high or Fable/low",
            "X** = Opus/high or Fable at medium\u2013xhigh",
            "never two writers on the same artifacts",
            "Security keeps its capability split",
            "never include Fable",
            "`plan-verifier` returns READY/REVISE",
            "`verifier` returns CONFIRMED/REFUTED",
            "Do not stack gates over the same failure surface",
            "profiles are **deployment presets**, not per-dispatch routes",
            "updates all pins transactionally",
            "cost per acceptable outcome",
            "External indices are priors only",
        ):
            self.assertIn(phrase, skill)
        # The Claude->Codex bridge was retired on 2026-09-14. This skill routed
        # it, so its vocabulary is the thing most likely to grow back by
        # accident - a second provider reappearing here would restore the route
        # without restoring the machinery that made it verifiable.
        lowered = skill.lower()
        for retired in ("codex", "bridge", "gpt", "cross-provider", "fallback"):
            self.assertNotIn(retired, lowered, "the bridge is retired")

    def test_no_surface_grants_a_claude_no_write_role_a_command(self) -> None:
        """The capability is a frontmatter fact; the prose kept contradicting it.

        `provider-routing` said the `verifier` "may run read-only checks in an
        isolated worktree" twelve lines after the same file said Claude
        no-write roles lack Bash, and the role file itself answers INCONCLUSIVE
        the moment a verdict needs a command. An operator routing on the first
        sentence spends a fresh-context dispatch to be told nothing
        (2026-08-06 review).

        Phrase assertions could not have caught it - the wrong sentence was
        new text, not a deleted phrase. So this reads the tool lists first and
        then requires every surface that says one of those roles runs something
        to say Codex in the same breath, which is the only provider where it is
        true.
        """
        no_write = ("verifier", "plan-verifier", "security-reviewer", "explore")
        for role in no_write:
            tools = frontmatter(f".claude/agents/{role}.md")
            self.assertNotIn(
                "Bash", tools,
                f"{role} gained a command surface; this test's premise is gone")
        # `Explore` is the deployed spelling of the recon role (2026-11-10);
        # the file path stays explore.md, so match both in prose.
        role_named = re.compile("`(?:" + "|".join((*no_write, "Explore")) + ")`")
        # Read only what follows the role name: "re-run it in main, since the
        # `verifier` gate covers..." describes the caller, not the leaf.
        capability = re.compile(
            r"\b(?:run|runs|running|execute|executes|command|commands|Bash)\b",
            re.IGNORECASE)
        offenders = []
        for path in (".claude/skills/provider-routing/SKILL.md",
                     ".claude/skills/baton-dispatch/SKILL.md",
                     *(f".claude/agents/{role}.md" for role in no_write)):
            flat = " ".join(read(path).split())
            for sentence in re.split(r"(?<=[.!?])\s+", flat):
                if "Codex" in sentence:
                    continue
                if any(capability.search(sentence, m.end(), m.end() + 90)
                       for m in role_named.finditer(sentence)):
                    offenders.append(f"{path}: {sentence}")
        self.assertEqual(
            offenders, [],
            "a Claude no-write role is described as running something; name "
            "the Codex twin in the same sentence or drop the claim")

    def test_dispatch_skills_have_non_overlapping_ownership(self) -> None:
        baton = read(".claude/skills/baton-dispatch/SKILL.md")
        provider = read(".claude/skills/provider-routing/SKILL.md")
        self.assertIn(
            "owns dispatch shape, grouping, briefs, collection, QC, and fixed records",
            baton,
        )
        self.assertIn("does not choose a provider/model", baton)
        self.assertIn(
            "Own model/role selection and verifier eligibility",
            provider,
        )
        self.assertIn("Record formats and QC mechanics stay in `baton-dispatch`", provider)
        self.assertNotIn("qc-gate-lines", provider)
        self.assertNotIn("[LEAF_DISPATCH]", provider)


class AppPromptSurfaceTests(unittest.TestCase):
    """One vendor's settings pages since 2026-09-14.

    `custom-instructions.md` was pasted into ChatGPT Personalization and shipped
    with the Codex bundle, so it left with it. Two tests went with it rather
    than being narrowed, because narrowing would have kept their names over a
    changed subject: `test_the_two_expert_prompts_move_the_audience_slider_together`
    asserted that a *pair* of hand-maintained prompts could not drift apart, and
    a pair needs two members; the manifest test asserted that the Codex prompt
    row did not displace that bundle's contract, and neither row exists now.
    """

    def test_app_prompts_keep_surface_ownership_and_action_boundaries(self) -> None:
        claude_chat = read(".claude/prompts/claude-app-profile.md")
        cowork = read(".claude/prompts/cowork-global-instructions.md")

        self.assertIn("Settings > Instructions for Claude", claude_chat)
        self.assertIn("Settings > Cowork > Global instructions", cowork)

        for prompt in (claude_chat, cowork):
            self.assertIn("explicit authority", prompt)
        self.assertIn("reopen each produced file", cowork)
        self.assertIn("produced artifacts and where to find them", cowork)

    def test_the_expert_declaration_stays_scoped(self) -> None:
        """`eli5`'s refutation condition (a), landed 2026-08-28 on the user's request.

        The survey said moving the reader assumption toward zero-baseline means
        changing every expert declaration or leaving a contradiction resident:
        one surface banning beginner explanations while another invites them is
        not a nudge, it is two different users.

        This pins a *preference*, not a rule - nothing about this file could
        have failed behaviourally, because it is pasted into a vendor's settings
        page by hand and no instrument reads it back.

        `cowork-global-instructions.md` is deliberately not here. It never
        carried an expert declaration to contradict, and its instructions govern
        deliverables rather than how an explanation is pitched.
        """
        prompt = read(".claude/prompts/claude-app-profile.md")
        # The expert declaration stays - it is what keeps "lead with the
        # answer" from decaying into a tutorial - but it is now scoped.
        self.assertIn("not at every topic", prompt)
        # And the ban it used to carry is inverted.
        self.assertIn("on first use", prompt)
        self.assertNotIn("beginner explanations", prompt)

        cowork = read(".claude/prompts/cowork-global-instructions.md")
        self.assertNotIn("not at every topic", cowork)

    def test_app_prompt_sources_are_managed(self) -> None:
        managed = set(deployment_manifest())
        self.assertIn(("main/claude/prompts", ".claude/prompts"), managed)


class DocumentationBudgetTests(unittest.TestCase):
    def test_prompt_surface_census_is_current(self) -> None:
        snapshot = ROOT / "docs/research/prompt-surface-census.json"
        command = [
            str(ROOT / "main/.agents/scripts/python3-run"),
            str(ROOT / "scripts/prompt-surface-census.py"),
            "--check",
            str(snapshot),
        ]
        result = subprocess.run(command, capture_output=True, text=True)
        self.assertEqual(result.returncode, 0, result.stderr)

        census = json.loads(snapshot.read_text(encoding="utf-8"))
        self.assertEqual(census["schema"], 1)
        self.assertEqual(set(census["providers"]), {"claude"})
        managed_sources = {source for source, _target in deployment_manifest()}
        self.assertNotIn("scripts/prompt-surface-census.py", managed_sources)
        for provider, skills_dir in (
            ("claude", "main/claude/skills"),
        ):
            expected_skills = {
                path.relative_to(ROOT).as_posix()
                for path in (ROOT / skills_dir).glob("*/SKILL.md")
            }
            provider_layers = census["providers"][provider]
            # Which layer a skill's metadata lands in depends on whether the
            # provider injects it; that none of them vanishes does not, and that
            # is what this pair protects. Before Codex injection was modelled
            # this read the resident layer alone, which is why relaxing it to
            # "somewhere" is paired with the exact split asserted below.
            metadata_records = [
                record
                for layer in ("resident", "dispatch")
                for record in provider_layers[layer]
                if record.get("kind") == "skill-metadata"
            ]
            dispatch_bodies = {
                record["path"]
                for record in provider_layers["dispatch"]
                if record.get("kind") == "skill-body"
            }
            self.assertEqual(
                {record["path"] for record in metadata_records}, expected_skills)
            self.assertEqual(dispatch_bodies, expected_skills)
            self.assertTrue(
                all(record["words"] > 5 for record in metadata_records),
                f"{provider} skill descriptions must be fully counted",
            )

        # A Claude skill is injected unless its frontmatter sets
        # `disable-model-invocation: true`; then it is absent until `/name`
        # pulls it in, so its metadata is a dispatch cost - and a budget
        # counting it as resident charges a ceiling for words no turn pays.
        # Observed on 2.1.285 (2026-09-30): a probe skill with the flag was
        # missing from the model's context while its twin without it was
        # present. The same rule once covered Codex's
        # `allow_implicit_invocation: false`. Read straight from the file
        # rather than through the census helper, or this would only assert
        # that the census agrees with itself.
        flag = re.compile(r"^\s*allow_implicit_invocation\s*:\s*(\S+)", re.M)
        manual = re.compile(r"^disable-model-invocation:\s*true\s*$", re.M)
        for provider, skills_dir in (
            ("claude", "main/claude/skills"),
        ):
            resident = {
                record["path"]
                for record in census["providers"][provider]["resident"]
                if record.get("kind") == "skill-metadata"
            }
            for path in sorted((ROOT / skills_dir).glob("*/SKILL.md")):
                relative = path.relative_to(ROOT).as_posix()
                config = path.parent / "agents" / "openai.yaml"
                found = (flag.search(config.read_text(encoding="utf-8"))
                         if config.is_file() else None)
                injected = not manual.search(frontmatter(relative)) and (
                    provider == "claude" or found is None
                    or found.group(1).strip("\"'") != "false")
                self.assertEqual(
                    injected, relative in resident,
                    f"{relative}: injected={injected} but resident="
                    f"{relative in resident}")
        for provider in ("claude",):
            self.assertEqual(
                set(census["providers"][provider]),
                {"resident", "dispatch", "roles"},
            )
            self.assertEqual(
                len(census["providers"][provider]["roles"]), len(ROLES)
            )
            # The always-loaded half of every role. Measuring role bodies only
            # left this surface out of the census entirely, so the budget below
            # had nothing to cap (2026-08-01 review).
            self.assertEqual(
                len([record
                     for record in census["providers"][provider]["resident"]
                     if record.get("kind") == "role-metadata"]),
                len(ROLES),
                f"{provider} resident layer is missing role metadata",
            )
            for layer in ("resident", "dispatch", "roles"):
                total = census["totals"][provider][layer]
                self.assertGreater(total["bytes"], 0)
                self.assertGreater(total["words"], 0)
                self.assertRegex(total["payload_sha256"], r"^[0-9a-f]{64}$")

    def test_resident_skill_metadata_stays_within_budget(self) -> None:
        """Cap the resident layer at its real load unit, not at the snapshot.

        Every skill's name and description is loaded into every session, so a
        long description is a permanent per-session cost — the same cost the
        contract budgets above exist to control. The census measured it, but
        nothing capped it: a description could grow without limit and the suite
        stayed green as soon as someone regenerated the snapshot. So this reads
        the sources, not `prompt-surface-census.json`, and the resident total
        below is the contract budget plus this one.

        Role metadata is capped on the same argument and for a sharper reason.
        `contract-slimming.md` names role frontmatter as a *destination* for
        content moved out of the resident contract, but a role's name and
        description are listed in every session just like a skill's — so a
        clause moved there was still resident while every budget here went
        green. That is the one way this ratchet could be paid off rather than
        met, which is why it is asserted next to the budget it protects
        (2026-08-01 review).
        """
        import importlib.util
        spec = importlib.util.spec_from_file_location(
            "prompt_surface_census", ROOT / "scripts/prompt-surface-census.py")
        census_module = importlib.util.module_from_spec(spec)
        spec.loader.exec_module(census_module)
        census = census_module.build_census()

        # Per-provider sum of skill metadata, in the same CJK-aware words the
        # document budgets use. Raising either is a deliberate decision with a
        # reason, exactly like raising a document budget.
        # Claude carries one more skill than Codex (baton-dispatch and
        # provider-routing against the single leaf-dispatch).
        # Raised 620/540 -> 660/580 on 2026-08-17 for `evidence-debugging`,
        # measured at 62 resident words on each provider against 25 of headroom.
        # Sized to what was measured and nothing more, which is why the same day
        # raised it again: 660/580 -> 730/650 for `test-first-change`, measured
        # at 70 words on each provider. The second raise is the point of the
        # first one's restraint - a ceiling left for a body not yet written is a
        # budget granted on an estimate, and this description was measured
        # twice, at 61 and then 70, because comparing it against the plan's own
        # contract section found an exclusion missing from it. A number set
        # before that comparison would have been the one that stuck.
        # 730/650 -> 790/710 on 2026-08-17, measured at 787/707. Both new
        # skills state their triggers in zh-TW as well as English now, which cost
        # 37 and 25 words. The reason is a measurement, not a preference: across
        # five replay batches these two loaded in 5 of 30 runs, and they were the
        # only two deployed skills whose descriptions carried no Chinese at all -
        # readable-zh-tw 121 characters of it, headroom-protocol 48,
        # experience-ledger 32, task-observer 15, these two zero - in a project
        # whose requests arrive in Chinese. readable-zh-tw is 176 words wide for
        # exactly this reason and has been since it landed.
        #
        # Whether skill selection is lexical is a hypothesis, not something this
        # repo has established. `skills_invoked` moving off 0 of 5 on `e1` is what
        # would support it; nothing here assumes it in advance.
        # 790 -> 934 on 2026-08-19 for `evidence-ladder`, measured at 916. On
        # Claude that raise buys nothing: the skill was already installed in
        # `~/.claude/skills` and already listed in every session, and the ratchet
        # simply could not see it - the coverage gap
        # `scripts/resident-pool-report.py` was written to measure.
        #
        # The Codex half of that same commit said "129 genuinely new resident
        # words" and raised 710 -> 853. That was false, and in the direction that
        # flatters the number: `allow_implicit_invocation: false` means Codex does
        # not inject the skill at all, so `evidence-ladder`, `evidence-debugging`
        # and `test-first-change` - 321 words between them - were being counted
        # against a ceiling while costing a Codex turn nothing. Nobody had read
        # what the flag does; the 2026-08-17 discovery probe had already recorded
        # those two skills missing from the session's skill list and it was read
        # as a discovery quirk rather than as a cost fact.
        #
        # The census now models it, so this counts the five skills Codex actually
        # injects: measured 515, ceiling 525. Flipping any of the three flags to
        # true fails this test until the ceiling is raised, which is the right
        # shape - the flip is what buys the resident cost, so the flip is where
        # the decision belongs.
        # 934 -> 968 and 525 -> 559 on 2026-08-26, for readable-zh-tw's
        # technical-doc scope. The rules themselves went into a reference, which
        # is unbudgeted because nothing loads it until the skill is selected -
        # but a reference the router never reaches is a file nobody opens, so
        # the applicability had to be stated where selection happens. 32 words
        # bought it on both providers: one trigger phrasing and one clause
        # naming the document kinds, in zh-TW and English because this is the
        # description users invoke in either language. The body absorbed only a
        # pointer and stayed inside its own ceiling (2023 of 2090), so this is
        # the only raise the change needed. Measured 949 and 548 + ~2%.
        #
        # 968 -> 834 on 2026-12-29: `evidence-ladder` became manual-only, so
        # its description is no longer resident. Measured 817 + ~2%.
        metadata_budgets = {"claude": 834}
        # The widest legitimate description today is readable-zh-tw at 209: it
        # states its triggers twice, in zh-TW and English, because it is the
        # one skill invoked by users in either language.
        per_skill_budget = 214
        for provider, budget in metadata_budgets.items():
            records = [record
                       for record in census["providers"][provider]["resident"]
                       if record.get("kind") == "skill-metadata"]
            self.assertTrue(records, provider)
            for record in records:
                self.assertLessEqual(
                    record["words"], per_skill_budget,
                    f"{record['path']}: resident skill metadata")
            self.assertLessEqual(
                sum(record["words"] for record in records), budget, provider)

        # Seven roles on each side. Claude spells them in agent frontmatter,
        # Codex in the `[agents.*]` registrations of config.merge.toml; both are
        # listed once per session. Measured today: Claude 136, Codex 61.
        role_metadata_budgets = {"claude": 140}
        # The widest role line today is 21 words. A proportional ratchet on a
        # unit this small rounds to no slack at all, which would make an
        # ordinary wording fix fail the suite; 24 is the smallest cap that still
        # refuses a moved paragraph.
        per_role_budget = 24
        for provider, budget in role_metadata_budgets.items():
            records = [record
                       for record in census["providers"][provider]["resident"]
                       if record.get("kind") == "role-metadata"]
            self.assertEqual(len(records), len(ROLES), provider)
            for record in records:
                self.assertLessEqual(
                    record["words"], per_role_budget,
                    f"{record['path']}: resident role metadata")
            self.assertLessEqual(
                sum(record["words"] for record in records), budget, provider)

        # The word caps above bound attention; they do not bound length. A
        # description made of long runs satisfies every one of them and is
        # still tens of kilobytes resident - the same hole the whole-file
        # ceiling closed for budgeted documents, still open on the metadata
        # records because those are not files (2026-08-03 review). Applied per
        # record, to both kinds, since the census already measures both.
        for provider in RESIDENT_CONTRACT_BUDGETS:
            for record in census["providers"][provider]["resident"]:
                if record.get("kind") not in ("skill-metadata", "role-metadata"):
                    continue
                ratio = record["bytes"] / record["words"]
                self.assertLessEqual(
                    ratio, MAX_BYTES_PER_WORD,
                    f"{record['path']}: {ratio:.1f} bytes per resident word; "
                    "the words are not what this description actually costs")

        for provider, budget in RESIDENT_CONTRACT_BUDGETS.items():
            self.assertLessEqual(
                census["totals"][provider]["resident"]["words"],
                budget.words + metadata_budgets[provider]
                + role_metadata_budgets[provider],
                f"{provider} resident layer "
                f"({budget.path} plus skill and role metadata)")

    def test_the_leverage_doc_does_not_copy_the_budget_numbers(self) -> None:
        """`contract-slimming` says the budgets live here and nowhere else.

        That rule was written for itself and the neighbouring document ignored
        it. `resident-context-options.md` carried a "現況" table of measured and
        capped pairs, and three weeks later every cell was wrong - contract 397
        against an actual 488, skill metadata 595 against 917 - while a section
        further down the same file stated 917. A document titled 現況盤點 that
        disagrees with itself is worse than one with no numbers, because its
        餘裕 column is what a trimming decision reads.

        So the numbers left and the commands that produce them stayed. This
        asserts the shape that came back last time: a `N / M` pair, which is how
        a measured-against-cap figure gets written. Prose about the structure,
        ratios and orders of magnitude is unaffected - none of that rots when a
        clause is added.
        """
        import re
        text = read("docs/research/resident-context-options.md")
        copied = re.findall(r"\b\d{2,4} / \d{2,4}\b", text)
        self.assertEqual(
            [], copied,
            "resident-context-options.md is copying budget figures again; the "
            "measured values belong to the census and the caps belong to this "
            "file, and a copy of either goes stale without anything failing")
        # And the replacement has to be reachable: the doc earns the right to
        # omit the numbers only by naming what produces them.
        for command in ("scripts/prompt-surface-census.py",
                        "scripts/resident-pool-report.py"):
            self.assertIn(command, text,
                          f"the doc drops the numbers without pointing at {command}")

    def test_resident_contracts_stay_dense(self) -> None:
        """What the word ceilings above cannot see: what the words bought.

        A contract can pass its word cap while padding every rule, while
        shredding one rule into six bullets, or while compressing until the
        prose no longer carries a subject. Each of those moves one of these
        three figures, and the caps come from the 2026-08-04 measurement of
        these same files, so nothing here tightens the state that shipped.

        Scope, so this is not read as more than it is: these are file-level
        aggregates. The 540/540 defect that motivated them was ten words in one
        clause and moved the filler ratio by about 0.005 - below anything a file
        aggregate can resolve. That class of change is caught per commit by
        `scripts/contract-operator-delta.py`, which reports operator deltas for
        a human to read. This test catches the sustained version: a document
        that drifts padded, shredded, or telegraphic over many edits.
        """
        for provider, budget in RESIDENT_CONTRACT_BUDGETS.items():
            text = read(budget.path)
            rules = len(rule_units(text))
            self.assertLessEqual(
                rules, budget.rules,
                f"{budget.path}: {rules} rules; each one dilutes the rest, so "
                "adding one is a decision to make here, not in the file")
            density = bytes_per_rule(text)
            self.assertLessEqual(
                density, budget.bytes_per_rule,
                f"{budget.path}: {density:.1f} bytes per rule")
            filler = filler_ratio(text)
            self.assertLessEqual(
                filler, budget.filler_cap,
                f"{budget.path}: {filler:.3f} of its English words carry no "
                "obligation")
            # The floor is the only guard pointing the other way. Every other
            # budget in this file rewards deletion, and past some point deletion
            # stops removing padding and starts removing grammar.
            self.assertGreaterEqual(
                filler, budget.filler_floor,
                f"{budget.path}: {filler:.3f} filler is below the floor - check "
                "that the compression left the sentences their subjects")

    def test_project_scoped_skills_pay_the_same_resident_ceiling(self) -> None:
        """The ratchet covered the deployed tier; one skill sat just outside it.

        `.claude/skills/harness-review` is a tracked symlink to the repo-root
        dev-only skill, so its name and description are resident in every
        session opened in *this* checkout - the one the maintainer opens most.
        The census enumerates `main/{claude,codex}/skills` and the budget above
        binds itself to `deployed_skill_files()`, so nothing measured it and
        nothing would have said a word as it grew (2026-08-02 review).

        Deliberately not folded into the census: the census answers "what does
        this repo ship", and this skill ships nowhere. It gets the same
        per-skill ceiling instead, which is the part that was missing - a limit,
        not a line item.
        """
        roots = sorted((ROOT / ".claude/skills").glob("*/SKILL.md"))
        self.assertTrue(roots, "no project-scoped skill found to budget")
        per_skill_budget = 180  # same ceiling as a deployed skill's metadata
        for path in roots:
            # Read literally: `read()` rewrites a `.claude/` prefix to the
            # deployable `main/claude/` source, and this skill has none.
            fields = path.read_text(encoding="utf-8").split("---", 2)[1]
            words = word_count(fields)
            self.assertLessEqual(
                words, per_skill_budget,
                f"{path.relative_to(ROOT)}: resident metadata is {words} words")
            # Words alone let 180 words of 200-character runs through at
            # ~34 KB. This skill is outside the census, so the ceilings the
            # census records get have to be applied here directly
            # (2026-08-03 review).
            ratio = len(fields.encode("utf-8")) / words
            self.assertLessEqual(
                ratio, MAX_BYTES_PER_WORD,
                f"{path.relative_to(ROOT)}: {ratio:.1f} bytes per resident word")
            longest = max(re.findall(r"\S+", fields), key=len)
            self.assertLessEqual(
                len(longest), MAX_UNBROKEN_RUN,
                f"{path.relative_to(ROOT)}: {len(longest)}-character unbroken run")
            # Resident cost buys routing, so it has to still describe when the
            # skill does *not* apply - the half a description usually loses first.
            self.assertIn("Do not use", fields, str(path.relative_to(ROOT)))

    def test_the_widest_description_keeps_every_trigger_it_pays_for(self) -> None:
        """A description is resident cost *and* the only routing surface.

        readable-zh-tw is the largest always-resident description in the repo,
        which makes it the standing trim candidate — and trimming it is the one
        edit whose damage no test here can see, because whether a skill loads is
        decided by a model reading this text, not by anything mechanical.

        Written before any trim, deliberately (2026-07-30). A trim was measured
        and then dropped: the honest saving was 19 words, ~2% of the resident
        tier, against a recall risk nothing could measure at the time. So the
        lock landed first and the description was left alone until it is
        actually near its ceiling.

        `evals/traps/s10-skill-recall` was built afterwards to close that gap
        and carries the dropped trim as its arm-B surface. It is still a
        model-in-the-loop eval, not a check this suite can run: these
        assertions are the cheap layer, the trap is the expensive one, and
        neither replaces the other.

        Word budgets push one way and recall pushes the other. Both are
        asserted, so whenever a trim does happen it has to come out of genuine
        duplication rather than out of the tokens that make the skill load.
        """
        frontmatter_text = frontmatter(".agents/skills/readable-zh-tw/SKILL.md")
        # Every phrasing a user is expected to invoke it by, in both languages.
        for trigger in ("去 AI 味", "說人話", "這段好 AI", "改自然一點",
                        "校對再發", "潤飾一下用字", "審查", "改寫",
                        "de-AI this text", "make it sound human",
                        "polish this zh-TW copy before publishing"):
            self.assertIn(trigger, frontmatter_text, f"lost trigger: {trigger}")
        # The scope clause the 2026-08-26 ceiling raise was paid for: the
        # technical-doc rules live in a reference, and this is the only text
        # that routes anyone to them.
        for scope in ("技術文檔", "technical docs"):
            self.assertIn(scope, frontmatter_text, f"lost scope: {scope}")
        # The document kinds are the recall surface for "look at this <thing>"
        # phrasings; dropping one silently stops the skill matching that ask.
        for kind in ("電子報", "社群貼文", "銷售頁", "文案", "客服信",
                     "簡報", "公告"):
            self.assertIn(kind, frontmatter_text, f"lost document kind: {kind}")
        # Exclusions are what stop it loading on work it would damage.
        for exclusion in ("逐字翻譯", "品牌", "事實查核", "設定檔",
                          "literal translation", "brand-voice mimicry",
                          "fact-checking", "code/log/config"):
            self.assertIn(exclusion, frontmatter_text,
                          f"lost exclusion: {exclusion}")

    def test_deployed_prose_stays_distilled(self) -> None:
        # Word budgets, not line budgets — a line count is gameable by long
        # lines; words track attention cost. Raising a budget is a deliberate
        # decision, not a mechanical bump.
        # Units are word_count() words: one per CJK character, one per other
        # non-space run — zh-TW prose pays the same attention tax as English.
        #
        # Scope narrowed 2026-08-08, from every markdown file to the fifteen the
        # manifest ships. A word ceiling is an instrument for *push* cost: bytes
        # a session pays for whether or not anyone wanted them, on every turn
        # (the two contracts) or on every dispatch (the skills). `docs/` is
        # *pull* cost — paid once, by a reader who asked, who can stop. The
        # dropped nineteen were never the expensive layer: none of them deploys,
        # and the manifest ships nothing under `docs/` at all.
        #
        # The 2026-08-07 comment that extended the ratchet to `docs/research/`
        # argued coverage symmetry (the unmeasured tier outweighed the measured
        # one), which is an argument about measurement, not about attention. It
        # bought a real cost: recording upstream evidence on 2026-08-08 required
        # three ceiling raises and three justification comments before the
        # evidence could land. Taxing the act of writing down what we learned is
        # the wrong place to spend a guardrail. Sprawl in the human tree is now
        # a report plus an order-of-magnitude guard, both below.
        #
        # The dropped entries' rationale is not lost; it is in git, attached to
        # the changes it explains. What it is no longer doing is gating a commit.
        budgets = {
            ".claude/CLAUDE.contract.md": RESIDENT_CONTRACT_BUDGETS["claude"].words,
            # -50 (2026-07-26): route resolution, priority selection, and
            # unavailability reporting moved to the on-demand `leaf-dispatch`,
            # where the invocation mechanics already lived. The ceiling drops
            # with the content — leaving it at 590 would just invite a refill,
            # and this file sat 2 words under it.
            # +90 (2026-07-23): record template and QC fraud checklist moved
            # in from the resident contract / provider-routing (net resident
            # payload down; skill is mandatory before every dispatch).
            # +150 (2026-07-28): v1.3.4 readiness-unit schema, security review
            # sequencing, and live-discovery ownership. These remain on-demand;
            # the census records their cost instead of charging resident turns.
            # +45 (2026-08-04): the five-pass verification cap and the
            # unchanged-candidate rule. The ledger has one local four-pass
            # fix-verify chain (four verifier dispatches on one target inside
            # 4.5 hours, 2026-07-28), so the cap sits above observed legitimate
            # work rather than being borrowed from an upstream number.
            # +22 (2026-08-04): net, after displacement. The cap above landed
            # as a bare "five" one paragraph away from a bare "one", over
            # different units, and a reader could only guess whether five
            # passes meant permission to spend the quota five times. Stating
            # the relation cost 40 words; tightening the paragraph returned 9
            # and merging the duplicated trigger-ownership sentence in the same
            # section returned another 9.
            # +74 (2026-08-21): two rules with no local equivalent, found by
            # rechecking the upstream this file distils. `cablate/baton` says to
            # fall back to direct execution when delegation repeatedly fails,
            # and `miyago9267/pilotfish-codex` 1.6.1 adds that a missing
            # reviewer receipt is not a user decision and permits no readiness
            # claim - two independent upstreams pointing at the same hole. Every
            # stop rule here was inside a leaf; nothing said what main may claim
            # when a leaf returns nothing. The second rule is upstream's slice
            # checkpoint. Written tight and not displaced: the sections they
            # land in state each rule once and there was nothing to trade.
            # Measured 1271 + ~2%.
            ".claude/skills/baton-dispatch/SKILL.md": 1297,
            # QC mechanics and fixed records belong to baton-dispatch; keep
            # provider-routing focused on route, fallback, and eligibility.
            # 1300 -> 666 on 2026-09-15: measured 652 + ~2%. The ceiling had sat at
            # more than twice the body since the Codex half of this skill left
            # on 2026-09-14, and a ceiling far above usage is room to regrow
            # into without anyone deciding to.
            ".claude/skills/provider-routing/SKILL.md": 666,
            # +45 (2026-07-25): invocation mechanics (fork_turns, spawn_argument
            # vs agent_config) moved out of the always-resident Codex contract
            # into this on-demand skill. The resident side of that trade is
            # visible above: AGENTS.contract.md model-ownership dropped ~23
            # words while staying under its own ceiling.
            # +85 (2026-07-26): the receiving side of the trade above. Paid
            # once per dispatch instead of once per task.
            # +160 (2026-07-28): Claude-twin readiness, security sequencing,
            # and discovery ownership; still paid only when dispatch proceeds.
            # +65 (2026-07-30): the ledger section now has to say how a native
            # Codex dispatch stages its own launch and completion. Claude gets
            # that from a hook and pays nothing for it here; on Codex it is the
            # dispatcher's step, so the instruction has to reach the dispatcher.
            # +25 (2026-08-04): the Claude twin of the verification cap. A cap
            # only one provider honours is the asymmetry these budgets exist to
            # expose, so both sides carry the identical sentence.
            # +23 (2026-08-04): net, the twin of the baton-dispatch entry
            # above. The same 40-word relation, the same 9-word tightening, and
            # 6 more from the "same surface" clause this section already stated
            # once. Measured size moved 1098 -> 1123; the file had been sitting
            # two words under its ceiling rather than on it.
            # +113 (2026-08-21): the twin of the entry above, plus one clause
            # the Claude side does not need - this side already had the ledger
            # half of a lost leaf (`--cancel` versus `failed`), so the new rule
            # names it to keep the two from being read as alternatives.
            # Measured 1212 + ~2%.
            # The four below were unbudgeted until 2026-07-30: the ceiling
            # existed on the three files someone had remembered, not on the
            # tier, so the largest dispatch-time surface in the repo
            # (readable-zh-tw) had no limit at all. Each is set at its measured
            # size plus ~2%, which is what the three above already are (100%,
            # 99%, 98% used). The number is not a researched threshold — the
            # repo's own sources say none is derivable
            # (docs/research/context-and-vendors.md) — it is a ratchet: growth
            # has to displace something or be argued for in the commit message.
            #
            # experience-ledger and readable-zh-tw are one source each, shared
            # by both providers through a symlink; both deployed surfaces are
            # listed because both are what a session actually loads.
            # 980 -> 735 on 2026-09-15: measured 720 + ~2%, after the bridge and
            # native-Codex instructions left the body on 2026-09-14.
            ".claude/skills/experience-ledger/SKILL.md": 735,
            # Largest dispatch-time body in the repo, and the one that states
            # its triggers twice (zh-TW and English) because either language
            # can invoke it. Trimming it is deliberately a separate task.
            # 2090 -> 2157 on 2026-09-03, and it is new content rather than a
            # refill. Two reports came back on work the skill had already passed:
            # a term was defined correctly but at the bottom of the section,
            # after it had appeared in the intro, a code sample and a call
            # signature. The rule it satisfied (`先具體，後命名`) is written for
            # prose being authored, where "first mention" and "where I am typing"
            # are the same place; editing an existing document separates them,
            # and nothing said to look. The new bullet says where the definition
            # goes, which is the half a sentence-level rule cannot carry. The
            # ceiling moved instead of something being displaced: the only
            # candidate was the attribution pointer, and cutting a one-source-of-
            # truth link to pay for a rule is the zero-headroom failure this file
            # already records twice. Measured 2115 + ~2%.
            ".claude/skills/readable-zh-tw/SKILL.md": 2157,
            # Claude's copies are thin pointers; Codex carries the procedure,
            # so the two sides of these two skills are genuinely different
            # files and get their own ceilings rather than a shared one.
            # Thin wrappers: frontmatter plus a pointer to the shared body (128 and
            # 137 words on 2026-09-15, within 5% of these ceilings).
            ".claude/skills/headroom-protocol/SKILL.md": 135,
            ".claude/skills/task-observer/SKILL.md": 145,
            # 770 -> 810 on 2026-08-31, and the ratchet's own rule says to argue
            # for it here. The added clause is the untrusted-input boundary:
            # observed text is data, not instruction. It earns resident words on
            # the axis docs/research/context-and-vendors.md separates - it is a
            # procedural/permission clause, the kind this repo has measured a
            # gain from (1/4 -> 3/3 exact-template), not repo knowledge, which
            # external work bounds at no measurable gain. This skill in
            # particular writes what it reads into a ledger that outlives the
            # session, so an imperative copied in as a finding keeps arriving.
            # It was written twice before it fit: nothing here was displaced,
            # so the ceiling moved instead, which is the honest half of L6.
            # One source, symlinked to both providers: the plan forbids a wrapper
            # fork without refutable runtime evidence that the two sides need
            # different semantics, and there is none.
            #
            # 932 was set from "measured 914", and the file is 929 - so the
            # ceiling delivered 0.3% instead of the ~2% the comment above claims
            # for this tier, and said in writing that it had. Corrected 2026-08-17
            # to the real measurement, 929 + ~2%. The 914 was taken mid-edit and
            # never re-read; a number recorded next to what it measured is only
            # worth anything if it can be recomputed from the file, which this one
            # could not. Not a refill: nothing needed to fit.
            # 947 -> 984 and 931 -> 955 on 2026-08-17: the bilingual trigger
            # lists are in the frontmatter, and these ceilings cover the whole
            # deployed file. Measured 965 and 937 + ~2%, the same rule as the
            # tier above. The resident half of that cost is priced separately
            # in `metadata_budgets`, where the reason is recorded.
            # 984 -> 1038 on 2026-08-31, same clause and same argument as
            # task-observer above: captured output is data, not instruction. This
            # skill's whole job is to quote logs and tool results back, so the
            # ingestion path is the skill rather than an edge of it.
            # 1038 -> 1079 on 2026-09-05 for the bounded stop point (rebelytics 3.1):
            # the skill had two authorities and one gate and nothing about time,
            # so a defect that is not the deliverable could eat a session one
            # justified probe at a time. Five words displaced from the structure
            # pointer, which said the same thing twice; measured 1058 + ~2%.
            ".claude/skills/evidence-debugging/SKILL.md": 1079,
            # Same single source, same reasoning. Measured 913 + ~2%. Its worked
            # examples are not in here: upstream `tdd` is 38 lines of index whose
            # substance lives in two TypeScript references, and the replacements
            # are written in this repo's own languages, which makes them local
            # content. They live in `references/tuning.md`.
            # 955 -> 991 on 2026-08-17: upstream's vertical-slicing rule was
            # restored. Only its negative half had survived the first pass, and
            # re-fetching the pinned `tdd` showed the positive rule - one check,
            # one implementation, each a tracer bullet - had been dropped without
            # anyone recording it. Measured 971 + ~2%.
            ".claude/skills/test-first-change/SKILL.md": 991,
            # Adopted 2026-08-19, written in this repo rather than distilled, so
            # there is no ATTRIBUTION beside it. Measured 1172 + ~2%. It is the
            # third largest dispatch body here and the ceiling is set from what
            # it is, not from what the two distilled skills came out at - it
            # carries a six-level ladder, four evidence rules and a recording
            # table, and compressing it to look like its neighbours would be
            # rewriting working prose to match a shape.
            # 1195 -> 1295 on 2026-08-31. The file sat at exactly 1195, and the
            # clause that would not fit is the one the day argued hardest for:
            # an absence claim is worth what the probe covered, and a one-liner
            # is an instrument. Six absence readings were acted on that day and
            # every one was an ad-hoc grep or sed, which is precisely why the
            # existing 'calibrate the instrument' rule never fired - it reads as
            # being about built tools. The detail went to references/ first
            # (L3 before L6); what remains here is the rule itself, and it does
            # not fit in the space freed. Nothing was displaced.
            # +20 (2026-09-14): a pointer, not a rule. The coverage procedure -
            # the dial, the irreversible-action exception, and the one finding
            # that reopens the question - is in `references/coverage.md`, where
            # it costs nothing until read. What the body had to gain is the
            # sentence that makes it reachable, since a reference no section
            # names is a file nobody opens.
            # The body moved behind a thin manual-only wrapper on 2026-12-29,
            # with its ceiling unchanged.
            ".agents/skills/evidence-ladder/SKILL.md": 1315,
            # Wrapper measured 171 + ~5%.
            ".claude/skills/evidence-ladder/SKILL.md": 180,
            # Added 2026-11-10: the house rules after ASD-STE100. Measured
            # 637 + ~2%.
            ".claude/skills/technical-writing/SKILL.md": 650,
            # The two wrapper-backed bodies. Each was budgeted through the Codex
            # bundle's copy of the same file - one source, two deployed surfaces,
            # one ceiling written on the surface that has since left. These are
            # the same ceilings, now written on the source instead, so nothing
            # tightens or loosens: measured 794 of 810 and 226 of 235 today.
            ".agents/skills/task-observer/SKILL.md": 810,
            ".agents/skills/headroom-protocol/SKILL.md": 235,
            # Added 2026-12-15: distilled from EGM's drift report; manual-only
            # on Claude through a thin wrapper, so it ships two files. The
            # shared body measured 437 after the wording pass that took its
            # definitions out of upstream's phrasing, the wrapper 145; each
            # + ~5-10%.
            ".claude/skills/doc-drift/SKILL.md": 160,
            ".agents/skills/doc-drift/SKILL.md": 460,
        }
        self.assertEqual(
            {path for path in budgets if "/skills/" in path},
            deployed_skill_files(),
            "every deployed skill is budgeted or the ceiling is back to being "
            "whatever someone remembered to list")
        # The scope rule, asserted rather than trusted to the reader. Without it
        # the dict drifts back to covering whatever someone remembered to list,
        # which is how a bundle file that ships nowhere
        # (`main/claude/plans/orchestration-plan.md`) came to carry a ceiling
        # that gated commits for two weeks.
        for path in budgets:
            self.assertTrue(
                is_deployed(path),
                f"{path}: budgeted but the manifest does not ship it, so no "
                "session pays for it; budgets bind on push cost only")
        for path, limit in budgets.items():
            self.assertLessEqual(word_count(read(path)), limit, path)

        # The word unit counts a run of non-space text as one word, so a single
        # unbroken run — a giant URL, a minified block, a pasted payload — costs
        # one budget unit no matter how much context it actually occupies. Cap
        # the run length so the budget cannot be evaded that way. The longest
        # legitimate run in these files today is a 106-character markdown link.
        for path in budgets:
            longest = max(re.findall(r"\S+", read(path)), key=len)
            self.assertLessEqual(
                len(longest), MAX_UNBROKEN_RUN,
                f"{path}: {len(longest)}-character unbroken run evades the word "
                f"budget; break it up or link to it: {longest[:80]}")

        # Capping one run is not capping the file: many legal runs evade the
        # word budget just as well as one illegal one. A 520-word file of
        # 200-character runs satisfies both ceilings above at 104 KB, so the
        # ratchet also has to bound what a word is allowed to cost.
        for path, limit in budgets.items():
            text = read(path)
            words = word_count(text)
            ratio = len(text.encode("utf-8")) / words
            self.assertLessEqual(
                ratio, MAX_BYTES_PER_WORD,
                f"{path}: {ratio:.1f} bytes per word against a {limit}-word "
                "budget; the words are not what this file actually costs")

    def test_the_human_tree_has_a_sprawl_guard_not_a_budget(self) -> None:
        # Deliberately not a budget. No per-file ceiling, no raise per edit, no
        # justification comment for ordinary growth: `docs/` is pull cost, and
        # a reader who opens a long document chose to. What this catches is the
        # one failure a reader cannot choose their way out of — a document that
        # has stopped being a document.
        #
        # This comment used to say the ceiling sat an order of magnitude above
        # anything the tree had held, naming model-evidence.md at ~6.9K words.
        # That stopped being true and nothing said so: the largest document on
        # 2026-08-19 is docs/research/landing-log.md at 13,765 words, 69% of the
        # ceiling. The headroom is 1.45x, not 10x.
        #
        # That matters most for the append-only journals (landing-log,
        # lifecycle-replay, clause-pricing), which grow by design and will reach
        # this number. When one does, the remedy is the one docs/README.md rule
        # 8 already names — split it, here by period, since a journal has no
        # other seam — and never to raise the constant.
        #
        # The shape is borrowed from MAX_BYTES_PER_WORD, whose own comment says
        # a guard like this "must never become a second, tighter word budget".
        # Sizes are reported, not asserted, by `scripts/docs-size-report.py`,
        # which splits the tree into the guidance tier that has to stay true and
        # the evidence tier that does not.
        for path in sorted((ROOT / "docs").rglob("*.md")):
            relative = path.relative_to(ROOT).as_posix()
            words = word_count(path.read_text(encoding="utf-8"))
            self.assertLess(
                words, DOC_SPRAWL_CEILING,
                f"{relative}: {words} words. This is not a budget overrun, it "
                "is a document that outgrew its single responsibility - split "
                "it or move sections to the doc that owns them")

    def test_no_single_test_file_is_most_of_the_suite(self) -> None:
        """The sprawl guard the test tree did not have.

        `test_mechanisms.py` held 175 of 388 tests across 15 classes before
        2026-08-20, including 71 about `evals/replay/` that used no name from
        the rest of the file. A file called "mechanisms" holding 45% of every
        assertion in the repo is the same failure `DOC_SPRAWL_CEILING` catches
        one directory over, and nothing was looking.

        Counted by collecting the suite rather than by grepping for `def test_`:
        a grep sees 396 where the loader sees 388, because docstrings quote test
        names, and a guard that miscounts by 2% invites being ignored.
        """
        loader = unittest.TestLoader()
        suite = loader.discover(str(ROOT / "main/claude/tests"), pattern="test_*.py")

        def flatten(item):
            if isinstance(item, unittest.TestSuite):
                for child in item:
                    yield from flatten(child)
            else:
                yield item

        per_file: dict[str, int] = {}
        for case in flatten(suite):
            per_file[type(case).__module__] = per_file.get(
                type(case).__module__, 0) + 1
        total = sum(per_file.values())
        self.assertGreater(total, 100, "the suite failed to collect")

        worst, count = max(per_file.items(), key=lambda item: item[1])
        self.assertLessEqual(
            count / total, TEST_SHARE_CEILING,
            f"{worst}.py holds {count}/{total} tests "
            f"({count / total:.0%}). This is not a budget overrun, it is a file "
            "that outgrew its subject - split it at a seam, as "
            "test_replay_scenarios.py was split out, and do not raise the "
            "constant")

    def test_human_docs_stay_half_width(self) -> None:
        """The sweep was a commit; without this it is not a rule.

        `docs/README.md` rule 7 says new prose is written half-width, and the
        2026-08-04 pass converted the tree. Nine `、` survived it in a file
        written on a branch that predated the sweep and merged after it, which
        is how every future regression will arrive - not from anyone disagreeing
        with the rule (2026-08-04 review).

        Scoped to human-facing docs, where the rule has no exceptions. All five
        exempt categories live outside this glob - verbatim external quotes,
        `readable-zh-tw` material, `evals/traps/**` fixtures, skill
        descriptions and user-facing templates, and full-width literals used as
        match data - so a failure here is drift and never a false positive.
        Quotes and dashes are excluded because they have no half-width form,
        which is rule 7's own carve-out.

        Tracked files only, and the sentence above about false positives is why.
        On 2026-08-17 an untracked note at the repo root turned this red — full
        width throughout, and correctly so, because it was nobody's deliverable
        and this rule is about what ships. A guard that fires on a scratch file
        in a dirty worktree teaches people to ignore it. `git ls-files` is the
        same boundary `scripts/evidence-check.py` already uses, and anything
        committed enters the scope on the same commit that adds it.
        """
        convertible = "，。、：；？！（）％＃＆＊＋－／＜＝＞＠［＼］＾＿｀｛｜｝"
        tracked = {
            (ROOT / name).resolve()
            for name in git("ls-files", "*.md").stdout.split()}
        offenders = {}
        for path in sorted(ROOT.glob("docs/**/*.md")) + sorted(ROOT.glob("*.md")):
            if path.resolve() not in tracked:
                continue
            marks = sorted({character
                            for character in path.read_text(encoding="utf-8")
                            if character in convertible})
            if marks:
                offenders[str(path.relative_to(ROOT))] = marks
        self.assertEqual(
            offenders, {},
            "full-width punctuation that has a half-width form (docs/README.md "
            "rule 7); convert it and put a space after the mark")

    def test_root_readme_reaches_every_area_without_restating_it(self) -> None:
        """The front door: value, one diagram, how to deploy, then pointers.

        This used to assert nine section titles and two diagrams, because the
        README carried the roster, the routing table and the dispatch record
        format itself. Those have owners now - the roster is Harness-layer
        material, routing and the records are Graph-layer - so asserting the old
        titles would pin the README to duplicating them (2026-08-20).

        What replaces it is the property the section names were standing in for:
        every area is *reachable*. A link is enough; a copy is not, which is why
        the diagram count is capped rather than floored.
        """
        readme = read("README.md")
        self.assertEqual(
            readme.count("```mermaid"), 1,
            "one diagram at the front door - the deployment topology. The "
            "runtime loop and the four-layer map belong to docs/architecture/")

        for section in ("架構速覽", "快速部署", "機制與護欄", "管理邊界", "文件導覽"):
            self.assertIn(f"## {section}", readme, section)

        for target in (
            "docs/README.md",
            "docs/architecture/architecture.md",
            "docs/architecture/context-engineering.md",
            "docs/architecture/harness-engineering.md",
            "docs/architecture/loop-engineering.md",
            "docs/architecture/graph-engineering.md",
            "docs/setup.md",
            "docs/research/README.md",
            "main/claude/README.md",
            "main/.agents/README.md",
        ):
            self.assertIn(f"({target})", readme,
                          f"{target} is unreachable from the front door")

    def test_documentation_navigation_links_resolve_locally(self) -> None:
        paths = [
            "README.md", "docs/README.md", "main/claude/README.md",
            "main/.agents/README.md",
        ]
        missing = []
        for path in paths:
            base = (ROOT / path).parent
            for target in re.findall(r"\[[^\]]+\]\(([^)]+)\)", read(path)):
                if target.startswith(("http://", "https://", "mailto:", "#")):
                    continue
                local = target.split("#", 1)[0]
                if local and not (base / local).resolve().exists():
                    missing.append(f"{path}: {target}")
        self.assertEqual(missing, [])

    def test_every_tracked_document_links_somewhere_that_exists(self) -> None:
        """The test above reads five README files. Nothing read the other 143.

        Found on 2026-08-17 by checking M4's "documentation links resolve" item
        by hand instead of reading it off a green suite: two links written the
        same day, in the two new skills' tuning files, were off by one directory
        level and no test looked at either file. The narrow test was not wrong -
        it guards the navigation surface it names - it was just being read as
        cover for every document.

        Anchors are checked too, because a renamed heading kills a deep link
        silently and this repo uses them (the plan and research docs link into
        each other's sections). The slug rule is calibrated against the 40
        anchors currently in this tree, English and CJK - it is not GitHub's
        algorithm and should not be described as one, so a heading using
        punctuation this repo has not used yet could produce a false red. On any
        mismatch the message prints the headings it computed, which makes that
        case one glance to tell apart from a real break.

        Same-file links - `(#heading)` with no path - are checked from
        2026-08-20. They were invisible before, because the target group
        required at least one character and a bare anchor has none. Two were
        broken the whole time: when README and landing-log split on 2026-08-17,
        two links kept pointing at headings that had moved to the other file,
        and a link that resolves to nothing in its own document is exactly what
        this test claims to catch.
        """
        link = re.compile(r"\[[^\]]*\]\(([^)#\s]*)(#[^)\s]*)?\)")
        broken = []
        tracked = git("ls-files", "*.md").stdout.split()
        for name in tracked:
            path = ROOT / name
            for target, anchor in link.findall(path.read_text(encoding="utf-8")):
                if target.startswith(("http://", "https://", "mailto:")):
                    continue
                if not target and not anchor:
                    continue
                dest = path if not target else (path.parent / target).resolve()
                if not dest.exists():
                    broken.append(f"{name} -> {target}")
                    continue
                target = target or name
                if not anchor or dest.suffix != ".md":
                    continue
                headings = {
                    re.sub(r"[^\w一-鿿-]", "", head.lower().replace(" ", "-"))
                    for head in re.findall(
                        r"^#+\s+(.*)$", dest.read_text(encoding="utf-8"), re.M)}
                if anchor[1:].lower() not in headings:
                    broken.append(
                        f"{name} -> {target}{anchor}: no such heading in "
                        f"{target}; it has {sorted(headings)}")
        self.assertEqual([], broken, f"{len(tracked)} tracked documents scanned")

    def test_documented_baseline_matches_runtime_contract(self) -> None:
        plan = read_repo("docs/plans/orchestration-state.md")
        readme = read("README.md")
        # The literal date is the point: it fails whenever the plan's substance
        # is edited without the currency line being re-dated, which is the
        # cheapest guard this repo has against a document that says "current as
        # of" a date older than its own contents. Bump it deliberately, in the
        # same commit as the edit that made it stale. Bumped on 2026-08-20 when
        # the enforcement inventory gained `managed-target-guard`, and again on
        # 2026-09-15 when invariants 2 and 4 lost the Codex half they had kept
        # for a day after that bundle stopped deploying (2026-09-14): a leaf
        # cannot be re-dispatched to a sandbox this repo no longer ships, and
        # command-running verification stays in the main session.
        self.assertIn("Current as of 2026-09-15", plan)
        self.assertIn("MIT", readme)
        self.assertIn("Yuhuan", read("LICENSE"))
        self.assertIn("same-role, same-task-class", plan)
        self.assertNotIn("AR lead >=10pt", plan)

    def test_harness_engineering_keeps_role_boundaries_local(self) -> None:
        doc = read("docs/engineering-playbook.md")
        research = read("docs/research/model-evidence.md")
        self.assertIn("main-only 段必須短", doc)
        self.assertIn("角色檔要自足", doc)
        self.assertIn("每個可接受成果的預期總成本", doc)
        self.assertIn("完整主張可反駁的最小整合邊界", doc)
        self.assertIn("stable brief", doc)
        self.assertIn("研究摘要不再複製容易過期的 route 表格", research)

    def test_every_skill_that_ingests_outside_text_says_it_is_not_instruction(self) -> None:
        """Text a skill reads can be written to steer the agent reading it.

        Four skills take in bytes the user did not write: `upstream-distillation`
        fetches upstream skill bodies, `evidence-debugging` captures logs and
        tool output, `task-observer` records session content into a durable
        ledger, and `readable-zh-tw` rewrites drafts handed in from outside.
        An upstream `SKILL.md` is *written* in imperatives - "invoke this before
        the first tool call" - so this is the ordinary case, not the adversarial
        one. Only `readable-zh-tw` said so, distilled from `speak-human-tw` on
        2026-07-20; the other three relied on the habit of reading quotations as
        quotations, and on 2026-08-31 `upstream-distillation` ingested two such
        bodies with nothing in it saying to.

        `harness-review` is deliberately not on this list. It reads this
        repository, the manifest, the tests and machine-local state - sources
        the user owns - so its exposure is a different and much thinner shape.
        Recorded here rather than left silent, because a roster that just omits
        it looks the same whether it was judged or never considered.

        The assertion is on the idea, not one phrasing: each skill spells the
        boundary in the language its body is written in, and matching a single
        sentence would price the wording instead of the rule.
        """
        ingests = {
            "upstream-distillation": ROOT / ".agents" / "skills",
            "evidence-debugging": ROOT / "main" / ".agents" / "skills",
            "task-observer": ROOT / "main" / ".agents" / "skills",
            "readable-zh-tw": ROOT / "main" / ".agents" / "skills",
        }
        # Either language, and the reference files count: `readable-zh-tw`
        # carries its boundary in `references/rewrite-mode.md`, which is where
        # its rewrite mode actually reads the draft.
        # "evidence" where the material is the object of study, "data" where it
        # is merely being processed; both name the same boundary.
        says_data_not_instruction = re.compile(
            r"(data|evidence), not (an )?instruction|是資料[,，]?\s*不是指令", re.I)
        missing = []
        for skill, parent in sorted(ingests.items()):
            home = parent / skill
            self.assertTrue(home.is_dir(), f"{skill} is not where this test looks")
            carried = any(says_data_not_instruction.search(
                path.read_text(encoding="utf-8"))
                for path in home.rglob("*.md"))
            if not carried:
                missing.append(skill)
        self.assertEqual(
            [], missing,
            "these skills read text from outside and do not say that text is "
            "not an instruction; add the boundary where the skill does the "
            "reading")

    def test_every_shared_skill_states_the_same_identity_on_both_surfaces(self) -> None:
        """A skill names itself three times, and a rename can miss one silently.

        The directory, the frontmatter `name`, and the `$name` inside
        `agents/openai.yaml`'s `default_prompt` are three independent spellings
        of one identity. Claude routes on the first two; Codex hands the third
        to the user as the way to invoke the skill. Nothing else compares them,
        so a rename that updates the folder and the frontmatter — the two a
        grep for the old name finds — leaves Codex offering a prompt that
        invokes nothing, and every existing check stays green.

        This is the one gap the skill-creation baseline had: upstream's
        `skill-creator` validates frontmatter shape and never looks at the
        Codex interface, while this repo's own checks price the metadata
        without reading it for agreement. Written once here rather than per
        skill, so the next skill inherits it.
        """
        skills = sorted(
            p for p in (ROOT / "main/.agents/skills").iterdir() if p.is_dir())
        self.assertTrue(skills, "no shared skills found")
        for skill in skills:
            with self.subTest(skill=skill.name):
                head = re.match(
                    r"^---\n(.*?)\n---",
                    (skill / "SKILL.md").read_text(encoding="utf-8"), re.S)
                self.assertIsNotNone(head, f"{skill.name}: no frontmatter")
                declared = re.search(r"^name:\s*(\S+)\s*$", head.group(1), re.M)
                self.assertIsNotNone(declared, f"{skill.name}: no name in frontmatter")
                self.assertEqual(
                    declared.group(1), skill.name,
                    f"{skill.name}: frontmatter name disagrees with its directory")

                interface = skill / "agents/openai.yaml"
                self.assertTrue(
                    interface.exists(),
                    f"{skill.name}: no agents/openai.yaml, so Codex gets no interface")
                prompt = re.search(
                    r"default_prompt:\s*\"(.*?)\"",
                    interface.read_text(encoding="utf-8"), re.S)
                self.assertIsNotNone(
                    prompt, f"{skill.name}: openai.yaml has no default_prompt")
                self.assertIn(
                    f"${skill.name}", prompt.group(1),
                    f"{skill.name}: default_prompt invokes a different skill")

    def test_every_shared_skill_appears_in_the_readme_that_indexes_its_peers(self) -> None:
        """Installing a skill wires six machine-checked surfaces and one nobody checked.

        `INSTALLED.txt`, both symlinks, both manifest rows and the budgets all
        have assertions. The human indexes did not, so `evidence-debugging` and
        `test-first-change` were absent from all three READMEs that list every
        one of their peers - and both a review of M2 and a review of M3 walked
        past it, which is what an unchecked convention looks like after two
        chances.

        The roster and the index are independent sources, so this compares them
        rather than looking for a heading. A provider README only has to carry
        the name where that provider actually deploys it, which the manifest
        decides, not this test.
        """
        installed = read(".agents/skills/INSTALLED.txt").split()
        self.assertTrue(installed, "no shared skills listed")
        shared_index = read(".agents/README.md")
        missing = []
        for name in installed:
            if f"skills/{name}/" not in shared_index:
                missing.append(f"main/.agents/README.md: {name}")
            for provider in ("claude",):
                if not (ROOT / f"main/{provider}/skills/{name}").exists():
                    continue
                if name not in read(f".{provider}/README.md"):
                    missing.append(f"main/{provider}/README.md: {name}")
        self.assertEqual([], missing)

    # Empty since 2026-08-19. `readable-zh-tw` was the one entry, on the
    # grounds that "retro-fitting a SHA means resolving what that tag pointed
    # at, which nobody can do from here" - and that premise was simply wrong.
    # Both halves of that were wrong. The tag resolves in one API call, and
    # resolving it would not have helped: the 2026-08-19 recheck found the skill
    # was distilled from master on 2026-07-18, not from v1.4.0 at all, and the
    # ATTRIBUTION now pins that commit. The ceiling was written as one and
    # shrinking; it shrank because somebody checked the reason rather than the
    # number, and checking it also corrected the pin.
    ATTRIBUTION_WITHOUT_A_COMMIT: set[str] = set()

    # Files that state which upstream commit the distillation was made against.
    # Adding one here is how a new document joins the set that must move together
    # when upstream does; the test below is what makes forgetting it visible.
    UPSTREAM_PIN_SITES = (
        "main/.agents/skills/evidence-debugging/ATTRIBUTION.md",
        "main/.agents/skills/test-first-change/ATTRIBUTION.md",
        "docs/research/upstream-distillation-ledger.md",
        "docs/research/mattpocock-skills-integration.md",
        "docs/research/README.md",
        "scripts/upstream-recheck.sh",
    )

    def test_every_document_naming_the_upstream_pin_names_the_same_one(self) -> None:
        """Seven files state which upstream commit this was distilled against.

        Two ATTRIBUTIONs, the ledger, the research doc, the research index, the
        plan and the recheck script's default. When upstream moves they all move;
        update six and the seventh goes on describing a different body of text
        silently - the exact failure a pin exists to prevent.

        A single source is not available. The ATTRIBUTIONs deploy outside this
        repo and have to stand alone, and the script needs a default it can run
        with. So the sites are checked for agreement instead.

        Checked as presence rather than by hunting for wrong values, because the
        first draft did the latter and flagged three legitimate entries: the
        superseded mattpocock pin recorded as history, Pilotfish's tag commit, and
        one of this repo's own commit SHAs. Hex is a shared alphabet; "does every
        site carry the current pin" is the question that has one answer.
        """
        reviewed = re.search(
            r"\*\*Reviewed commit\*\*: `([0-9a-f]{40})`",
            read(".agents/skills/evidence-debugging/ATTRIBUTION.md"))
        self.assertIsNotNone(reviewed, "the attribution states no reviewed commit")
        pin = reviewed.group(1)

        missing = []
        for name in self.UPSTREAM_PIN_SITES:
            path = ROOT / name
            self.assertTrue(path.is_file(), f"{name}: a pin site that no longer exists")
            text = path.read_text(encoding="utf-8")
            if not any(pin.startswith(token) and len(token) >= 7
                       for token in re.findall(r"\b[0-9a-f]{7,40}\b", text)):
                missing.append(name)
        self.assertEqual(
            [], missing,
            f"these state no upstream pin matching {pin[:12]}; when it moves, "
            "every site in UPSTREAM_PIN_SITES moves with it")

        # The two ATTRIBUTIONs carry the licence obligation, so theirs is the
        # full SHA and has to be identical, not merely a compatible prefix.
        for skill in ("evidence-debugging", "test-first-change"):
            with self.subTest(skill=skill):
                found = re.search(
                    r"\*\*Reviewed commit\*\*: `([0-9a-f]{40})`",
                    read(f".agents/skills/{skill}/ATTRIBUTION.md"))
                self.assertIsNotNone(found, f"{skill}: no full reviewed commit")
                self.assertEqual(pin, found.group(1))

    # The same three-site shape for the other upstream. `readable-zh-tw` is
    # distilled from `speak-human-tw`, and its pin is stated in its ATTRIBUTION,
    # in the research doc's table, and as the recheck script's default. Each
    # site is paired with the pattern that reads its *operative* value, not any
    # mention of it - see the test.
    READABLE_PIN_SITES = (
        ("docs/research/readable-zh-tw-upstream.md",
         r"\| 我方 pin \| `([0-9a-f]{40})`"),
        ("scripts/readable-zh-tw-recheck.sh",
         r'SHA="\$\{1:-([0-9a-f]{40})\}"'),
    )

    # `test_the_twin_attributions_pin_the_same_commit` stood here until
    # 2026-09-14. It held that `baton-dispatch`'s ATTRIBUTION and its
    # `leaf-dispatch` twin cite the same commit, because the same distillation
    # was described from two directories and a reader could land in either. One
    # of those directories is gone, so the invariant has one operand and no
    # twin to disagree with it. What it was protecting - a pin that is a full
    # commit and moves everywhere at once - is still held by
    # `test_the_other_upstreams_pin_moves_everywhere_at_once` below and by
    # UPSTREAM_PIN_SITES above.

    def test_the_other_upstreams_pin_moves_everywhere_at_once(self) -> None:
        """The mechanism above covered one upstream, so the other one drifted.

        On 2026-08-24 `speak-human-tw`'s pin advanced 8f1cdb5 -> aa37c20b. The
        ATTRIBUTION moved; the research doc's table and the recheck script's
        default did not, and stayed two days behind until someone read all three
        (2026-08-26). Nothing was wrong with the *bytes* - every advance on this
        upstream has been star-history churn outside the six distilled files -
        but the script was defaulting to a commit its own ATTRIBUTION no longer
        claimed, which is what a pin exists to prevent.

        Operative values, not presence, and that is the one place this differs
        from the test above. Presence was the first draft and it passed against
        a deliberately reverted default: both of these files narrate the pin
        history in prose, so the current SHA appears in them whether or not the
        line that does the work carries it. A check the drift walks straight
        through is worse than none. The sites here each have exactly one
        operative spelling - a table cell and a shell default - so the stricter
        form is available; where it is not, presence is the honest fallback.

        Deliberately a second test rather than a parameterisation of the one
        above: this repo already records the two near-identical recheck scripts
        as a reason to parameterise someday, on the grounds that two is not yet
        a pattern (docs/research/readable-zh-tw-upstream.md).
        """
        stated = re.search(
            r"蒸餾自：`([0-9a-f]{40})`",
            read(".agents/skills/readable-zh-tw/ATTRIBUTION.md"))
        self.assertIsNotNone(stated, "the attribution states no distilled commit")
        pin = stated.group(1)

        for name, pattern in self.READABLE_PIN_SITES:
            with self.subTest(site=name):
                path = ROOT / name
                self.assertTrue(path.is_file(), "a pin site that no longer exists")
                found = re.search(pattern, path.read_text(encoding="utf-8"))
                self.assertIsNotNone(
                    found, "no line matching this site's operative pin spelling; "
                           "if the file was restructured, move the pattern with it")
                self.assertEqual(
                    pin, found.group(1),
                    "states a different pin from the ATTRIBUTION; when it moves, "
                    "every site in READABLE_PIN_SITES moves with it")

    def test_every_attribution_pins_a_commit_and_carries_its_licence(self) -> None:
        """A version string is not an identifier, and a licence name is not a licence.

        Both halves come from things that went wrong rather than from a policy.
        The first: upstream `mattpocock/skills` moved twelve commits under an
        unchanged `v1.2.3` while the marketplace pin followed along, so an
        attribution naming only the release records a number that was true of
        two different bodies of text. The SHA is the only part that says what
        was read.

        The second: MIT and CC BY both require the notice to travel with
        substantial portions, so `- Licence: MIT` satisfies the sentence and not
        the obligation. This asserts a clause from the body of the licence, not
        its name, which is the difference between citing it and shipping it.

        What this does *not* check is whether the attribution classifies its
        borrowings correctly - a 2026-08-17 review found `evidence-debugging`
        listing one substantial portion where there were two, and no mechanical
        check could have caught that without upstream's text in the tree. That
        stays a review step, and it is written into each ATTRIBUTION's own
        recheck section. Reading this test as covering it would be the same
        mistake the redaction section made: a check keyed on the shape of the
        artifact standing in for its substance.

        The enumeration was `main/.agents/skills/*/ATTRIBUTION.md` until
        2026-08-28, and that was the hole rather than a detail. `fable-method`'s
        three gate lines had shipped near-verbatim in six deployed *role* files
        since 2026-07-22 with no notice attached, and nothing here could see
        them: a derivative that does not live in a skill directory was outside
        the walk. `scripts/upstream-pin-report.py` inherited the same blind spot
        by deriving its list from the files this test checks, so the repo's own
        answer to "which upstreams do we distil from" was four when it was five.
        Now both walk every `ATTRIBUTION.md` under `main/`, which is the set that
        actually carries the obligation.
        """
        attributions = sorted((ROOT / "main").rglob("ATTRIBUTION.md"))
        self.assertTrue(attributions, "no attributions found")
        # Since 2026-09-10 an ATTRIBUTION may also declare original work
        # (`SkillProvenanceTests`). Those carry no licence obligation and are
        # not derivations, so they neither pass through the checks below nor
        # count toward the floor - counting them would let a deleted notice
        # hide behind an added declaration.
        derived = [path for path in attributions
                   if SkillProvenanceTests.ORIGIN
                   not in path.read_text(encoding="utf-8")]
        # A floor, not a fixed number: a new derivation lands without editing
        # this test, while the set shrinking - a notice deleted with its
        # borrowing left in place - has to go red. The floor is therefore the
        # current count, and the first draft got this wrong: it said 6 against
        # an actual 7, which permitted exactly the single silent loss the
        # assertion claims to catch. Retiring a distillation is a decision, so
        # lowering this number is meant to cost an edit. Raised 7 -> 9 on
        # 2026-09-10 when `provider-routing` was traced to Pilotfish; the
        # first draft said 8, and a mutation that deleted that very notice
        # stayed green, which is the count the comment above warns about.
        # 9 -> 8 on 2026-09-14: `leaf-dispatch/ATTRIBUTION.md` went with the
        # Codex bundle. The floor tracks notices this repo still ships, so it
        # drops when a borrowing leaves and never when one loses its notice -
        # which is the direction this assertion exists to catch.
        # 8 -> 10 on 2026-12-15: doc-drift ships two notices (the shared
        # body and the Claude wrapper's symlink).
        self.assertGreaterEqual(
            len(derived), 10,
            "fewer attributions than known derivations; a notice was removed "
            "while its borrowing presumably stayed")
        for path in derived:
            label = path.relative_to(ROOT / "main").as_posix()
            with self.subTest(attribution=label):
                text = path.read_text(encoding="utf-8")
                self.assertRegex(
                    text, r"https?://\S*github\.com/\S+",
                    f"{label}: attribution names no upstream source")
                # One clause from the operative text of each licence this repo
                # actually derives from. Present means the notice shipped.
                self.assertTrue(
                    "WITHOUT WARRANTY OF ANY KIND" in text
                    # Apache-2.0 (doc-drift, 2026-12-15) words its clause
                    # in the plural.
                    or "WITHOUT\nWARRANTIES OR CONDITIONS OF ANY KIND" in text
                    or "WITHOUT WARRANTIES OR CONDITIONS OF ANY KIND" in text
                    or "creativecommons.org/licenses" in text,
                    f"{label}: attribution names a licence but does not "
                    "carry its text, which is what the licence requires")
                if path.parent.name in self.ATTRIBUTION_WITHOUT_A_COMMIT:
                    continue
                self.assertRegex(
                    text, r"\b[0-9a-f]{40}\b",
                    f"{label}: attribution pins no commit, so a later "
                    "reader cannot tell which upstream text was distilled")


class SkillProvenanceTests(unittest.TestCase):
    """Every skill says where it came from, and an original says so too.

    Q10 of the ECC plan. Fourteen skill directories (twelve bodies plus the
    two Claude thin wrappers), and until 2026-09-10 six of them had no
    provenance statement at all - the trail lived in research prose, where a
    reader of the skill would never look. The sample trace (`leaf-dispatch`,
    2026-09-08) found its upstream on the first try; the re-trace of the six
    found a second upstream (Pilotfish) that three *attributed* skills had
    been quoting near-verbatim under another project's notice. A missing file
    and an unexamined skill are the same bytes, which is why presence is a
    test and not a convention.

    Two forms, one file name. A derived skill carries source, full commit and
    licence text, checked by `test_every_attribution_pins_a_commit_and_carries_its_licence`.
    An original skill carries `**Origin**: this repository` and no full
    commit - so a provenance file can never be half a claim, and
    `scripts/upstream-pin-report.py`, which registers any file naming a URL
    and a SHA, never reads an original as an upstream.
    """

    SKILL_ROOTS = ("main/claude/skills",
                   "main/.agents/skills", ".agents/skills")
    ORIGIN = "**Origin**: this repository"

    def skill_directories(self) -> dict[Path, Path]:
        """Real directory -> first spelling. The provider trees hold symlinks
        to `main/.agents/skills`, and one body deployed three times is one
        skill; the Claude thin wrappers (three since 2026-12-15) are real directories with their
        own `SKILL.md` and count separately."""
        seen: dict[Path, Path] = {}
        for root in self.SKILL_ROOTS:
            for entry in sorted((ROOT / root).iterdir()):
                if entry.is_dir() and (entry / "SKILL.md").is_file():
                    seen.setdefault(entry.resolve(), entry)
        return seen

    def test_every_skill_carries_a_provenance_file(self) -> None:
        directories = self.skill_directories()
        # 14 -> 13 on 2026-09-14: one of the four skill roots was the Codex
        # bundle's. The floor still catches a walk that finds almost nothing,
        # which is what it is for.
        self.assertGreaterEqual(len(directories), 13,
                                "the skill walk found almost nothing")
        missing = sorted(shown.relative_to(ROOT).as_posix()
                         for real, shown in directories.items()
                         if not (real / "ATTRIBUTION.md").is_file())
        self.assertEqual(
            missing, [],
            "skills with no ATTRIBUTION.md: a derived one owes its upstream a "
            "notice, an original one says `**Origin**: this repository`; "
            "either way the answer is in the directory, not in docs/research")

    def test_an_original_says_so_and_pins_nothing(self) -> None:
        originals = derived = 0
        for real, shown in self.skill_directories().items():
            path = real / "ATTRIBUTION.md"
            if not path.is_file():
                continue
            label = shown.relative_to(ROOT).as_posix()
            text = path.read_text(encoding="utf-8")
            with self.subTest(skill=label):
                if self.ORIGIN in text:
                    originals += 1
                    self.assertNotRegex(
                        text, r"\b[0-9a-f]{40}\b",
                        f"{label}: an original that pins a commit is half a "
                        "claim, and the pin report would register it as an "
                        "upstream")
                    self.assertNotIn("Derived from", text, label)
                else:
                    derived += 1
                    self.assertRegex(text, r"https?://\S*github\.com/\S+",
                                     f"{label}: neither original nor sourced")
                    self.assertRegex(text, r"\b[0-9a-f]{40}\b",
                                     f"{label}: sourced but unpinned")
        self.assertGreater(originals, 0, "no original skill declared itself")
        self.assertGreater(derived, 0, "no derived skill found")

    #: Upstreams whose text ships inside a role directory, and what of theirs
    #: is in there. Two as of 2026-09-10; a third joins this dict on the commit
    #: that lands it, which is the same cost as adding its notice.
    ROLE_TEXT_UPSTREAMS = {
        "fable-method": "the INTENT/TWINS/AUTH gate lines",
        "pilotfish": "the four-field REVISE block and the security-executor "
                     "description sentence",
    }
    ROLE_DIRECTORIES = ("main/claude/agents/",)

    def test_each_upstream_shipping_in_a_role_file_names_that_directory(self) -> None:
        """A role directory cannot hold its own ATTRIBUTION.md.

        Both the client and `test_roles.py` read every `*.md` under
        `main/claude/agents/` as a role registration, so a notice dropped in
        there parses as a broken role - the reason the fable-method
        attribution sits in `main/.agents/scripts/`. The Codex side has the
        same shape with `*.toml`. So the notice lives elsewhere and has to say
        where its text ships, and a coverage statement nothing checks is one
        that disappears quietly on the next rewrite.

        The first version of this test asked whether *any* attribution named
        the directories, and mutation showed it was vacuous: stripping the
        naming out of the Pilotfish notice left it green, because the
        fable-method notice mentions the same directory for its own reasons.
        That is the substring-standing-in-for-the-property defect this repo
        keeps re-finding, so the property is per-upstream now: for each one,
        the file that names it must also name both directories.

        Naming only. Whether the classification inside is right is a reading,
        not an assertion - the pass that produced it is in the evidence tier.
        """
        for upstream, what in self.ROLE_TEXT_UPSTREAMS.items():
            with self.subTest(upstream=upstream):
                naming = []
                for path in sorted((ROOT / "main").rglob("ATTRIBUTION.md")):
                    text = path.read_text(encoding="utf-8").lower()
                    if upstream not in text:
                        continue
                    if all(d in text for d in self.ROLE_DIRECTORIES):
                        naming.append(path.relative_to(ROOT).as_posix())
                self.assertTrue(
                    naming,
                    f"{upstream} ships {what} inside the role directories, and "
                    "no attribution naming it says so; the notice has to name "
                    "where its text lands, because those directories cannot "
                    "carry one")


if __name__ == '__main__':
    unittest.main()
