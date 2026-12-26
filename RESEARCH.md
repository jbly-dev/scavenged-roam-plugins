[← Browse the index](README.md)

# Search record

These are dated observations, newest first. We checked public source, not runtime behavior; no plugins were installed or run. For current instructions see the [refresh workflow](AGENTS.md#refresh). The [original searches and directories](#where-we-looked) are in the December 25 baseline.

## Discovery audit and third refresh · 2026-12-26 07:23 UTC start

**947 community names in 411 repositories**, up from 943 in 407 at `ffedfb1`. We added five community names, updated 21 pins and retired one name. The separate lists have 44 built-ins and **10** P4 targets (one added). The totals still include the unresolved `ferdinando.vim` source.

### What would search alone recover?

Before adding any catalog seeds we saved 1,064 distinct GitHub `owner/repo` leads by route. We compared lowercased names with the **407 previous community repositories**. A hit means a reference, not a working link or a verified plugin. “Extra” counts repositories not already found above that row.

| Route | Distinct leads | Extra leads | Hits by route | Cumulative hits | Still missing |
| --- | ---: | ---: | ---: | ---: | ---: |
| Repository searches including forks | 1,039 | 1,039 | 389 | 389 | 18 |
| Roam v1 import, `filename:plugin.ts`, first 1,000 hits | 147 | 19 | 140 | 404 | 3 |
| GitHub links in the three directory READMEs | 290 | 6 | 271 | 407 | 0 |

- Repository search missed **68 listed names** in those 18 repositories, including four dotfiles repositories and nested integrations such as `tuist/tuist` and `lusor-ai/lusor`. The three directory recoveries were `justmytwospence/pifi` (`modules/roam`), `tavon-ai/pi-remote-session` (`roam`) and a stale link to `AlucarDWeb/pi-vim`. Neither live project said “Pi Roam” in its root README. Subsequent schema and package searches also found `pifi`.
- **406/407** old community sources were reachable. `ferdinando.vim` returned 404 for the folder, raw manifest and repository; the owner's public list no longer showed it. `sudoish.vim` is a different ID. We retained the last verified pin pending evidence of a move or retirement. A directory can preserve a dead URL, and recovering the previous list says nothing about projects absent from it.

### Beyond the previous list

- **New since the previous commit (06:17 UTC).** Manifest histories date `gdezan.chief` (Agents and delegation) to 06:38 and `yerson.loom` (Focus and planning) to 06:45. Chief was an unlisted sibling; Loom is nested in `yersonargotev/loom-code`.
- **Earlier candidates.** Repository search also found `anarcher.model-filter` (Models and providers) and `anarcher.session-outline` (Sessions and navigation). Their manifest commits date to December 22 and 23; the outline repository was created at 05:35 on December 26. Commit dates do not prove earlier public visibility or indexing.
- **Size-partitioned schema search** found one additional repository: `tomgeorge/dotfiles`. Its December 24 `tg.tailnet-host` (Machines and hosting) lives in `nix/modules/features/pi-roam-tailnet`. No `plugin.ts`: the maker and Roam server facet are both in `server.ts`. Neither the broad schema query nor the capped server query surfaced it.
- **Publisher check.** We checked the public repositories of all 273 previous owners across the three collections by latest push, paging back through December. We found 258 extra leads: Pi and dotfiles names pushed since December 1, plus Roam names and matching descriptions. One qualified: `cad0p/pi-steering/adapters/roam` has a December 22 manifest with the Roam schema but imports **P4** in `plugin.ts` and `worker.ts`. Neither repository search nor the P4 maker query found `pc.steering`, even excluding six large copies.

### Source reconciliation

We requested all 996 old folders and raw manifests anonymously; 995 matched name and title. We read complete recursive default-branch trees in 413 of 414 old repositories. In 52 at least one pin differed; we compared 61 old revisions, keeping pins for unrelated changes. `souliane.loops` imports the changed `tell` helper from `plugins/shared/session.ts` outside its folder. [Tenpi 1.6](https://github.com/moeghashim/tenpi/commit/760b79614248416c2df439d6877deb475248e7bf) explicitly retired `tenpi.scroll`; its manifest disappeared and the other four remain.

Across those trees, including unchanged heads, we matched **1,599** `plugin.json` paths by repository, folder and exact ID, reusing identical Git blob IDs. **994** matched existing rows. The other **605** were Chief, 461 upstream or mirror paths (copies, examples and tests), 45 occurrences of listed IDs elsewhere, 69 fixtures, probes or examples and 29 other formats without a title. No surviving catalog path changed ID. For example, the suite and standalone `ram4.dino` and `ian.hc-inbox` pairs have identical manifest and maker blobs. We kept the previous choices for collisions including `automations`, `local.web` and `atlas.github`. The [older crpier profile](https://github.com/crpier/dotfiles/tree/2675be1f643ca46b181835a779eac14e71a963fb/pi-roam-plugins) has the same manifest and maker blobs as the three retired entries, not new successors.

For all 27 additions and updates we checked the anonymous pinned folder, manifest, matching maker (25 in `plugin.ts`, `lihui.workbench` in `contract.ts`, `tg.tailnet-host` in `server.ts`), facet and intended purpose. We rechecked the API files of the unchanged 44 upstream direct children and nine prior P4 entries.

### Search limits and repeat checks

- We paged by 100 and checked totals, page lengths and `incomplete_results` (no flagged or failed search pages). We repeated the December 25 repository queries with forks, plus `fork:only` and the P4 dependency. Splitting `"pi roam" in:name,description,readme` by creation date (before December, December 1–15, December 16 onward) returned the same 720 repositories: 171 + 21 + 528.
- Counts grew during pagination: the maker search went from 966 to 1,009. We kept both original and size-partitioned code results, deduplicating by repository and exact path. Even the first small-file slices capped. Splitting again at 220, 321, 501, 1,001 and 4,001 bytes gave **1,376** maker-query paths (379 extra, three original hits not repeated), reaching **192/407** instead of 140. This is a query count, not a count of valid makers: GitHub also matched `web-plugin.ts`.
- For `"pi-roam-plugin.schema.json" filename:plugin.json`, splitting at 230, 270, 320, 400 and 600 bytes returned 1,597 distinct paths, including all 1,000 unsplit hits. These smaller queries found the tailnet plugin. We retained the union because even below the limit, separate runs can disagree.
- Before partitioning, schema, dependency, P4, contract, server and web searches added nine repositories beyond the initial 1,064 and no verified additions. Contract, server and both web queries hit the 1,000-result limit. We repeated all four in smaller slices.
- Including a targeted Vim follow-up, we checked 1,323 complete trees (910 outside the old sources, including 383 marked forks). We reconciled another 10,863 manifest paths outside the old sources, 10,529 under `apps/roam` or `apps/p4` in upstream copies. Eight other trees returned HTTP 409, including `jianjustin/pi-roam-plugins`; `Yoliani/pi-roam-claude-code` returned 404 in addition to the unavailable Vim source. No truncated trees. We did not list fork-only `pi.*` additions such as `pi.swarm` or the `nicabar.datastar` demonstration.

### Facet search follow-up · 2026-12-26 07:38–07:45 UTC

**641 additional paths, no new listings.** The smallest server slice recovered [Tailnet host](https://github.com/tomgeorge/dotfiles/tree/2cf4e1a1c258a1db7fe52d3ce2a1e3f37409fc40/nix/modules/features/pi-roam-tailnet), previously found only through the sliced schema search. The original server query reported 828 hits on page one but 1,080 on page ten.

We repeated the four capped Roam v1 import searches (`defineFacet` for server and web) with five inclusive `size:` ranges in bytes: 0–1,499; 1,500–3,499; 3,500–7,999; 8,000–17,999; 18,000–100,000,000. All 20 slices finished without a cap, failed page or `incomplete_results` flag. We kept the union with the original hits, counting each repository and exact path once.

| `filename:` | Original distinct paths | Paths per slice, in order | Union | Extra paths |
| --- | ---: | --- | ---: | ---: |
| `server.ts` | 1,000 | 454 · 357 · 223 · 124 · 49 | 1,207 | 207 |
| `contract.ts` | 1,000 | 372 · 264 · 198 · 110 · 60 | 1,004 | 4 |
| `web.tsx` | 924 | 537 · 442 · 236 · 100 · 29 | 1,344 | 420 |
| `web.ts` | 931 | 563 · 443 · 236 · 100 · 29 | 1,371 | 440 |
| All four, deduplicated | 2,941 | 1,389 · 1,064 · 657 · 334 · 138 | 3,582 | 641 |

The `web.ts` slices also returned all 1,344 `web.tsx` paths. Together the four searches went from 187 to 197 repositories (179 to 188 of the 407 previous community sources). All ten extra repositories had already been checked by other routes. Across 105 repositories, 635 extra paths fell under 578 previously reconciled manifest folders; six were app, benchmark, test or template files with no enclosing manifest. Comparing exact IDs against the catalog and earlier exclusions found no further eligible plugins. This measures the search index at query time, not all public code.

## Second refresh · 2026-12-26 UTC

**943 community names in 407 repositories**, up from 923 names at `5af68a5`. We added 19 names from seven known suites and four from new repositories, retired three names and updated 50 existing entries. The separate collections still have 44 built-ins and nine P4 targets.

- **Coverage.** We reopened all 976 previous folder links anonymously and matched the pinned manifest names and titles. We checked default branches and recursive trees for all 414 source repositories. In 48, at least one pin differed from the current head. After comparing trees, we updated 46 entries for implementation, manifest or dependency changes and moved four to new sources. We kept pins for unrelated commits.
- **Source moves.** Four standalone repositories gave way to suites already in the index. `rgbkrk.add-to-chat` and `reta.cloudflare` moved from archived repositories to `rgbkrk/pi-plugins` and `reta-ygs/pi-roam-plugins`. We chose the newer releases of `local.facelift` in `Mayhopar/i-need-to-pi` (now titled **Facelift**) and `ruter.agent-profiles` in `ruter/pi-roam-plugins`. We kept the full `manolo.household` plugin rather than counting its shopping-list pilot under the same name.
- **Retired names.** The [crpier update](https://github.com/crpier/pi-roam-plugins/tree/dc1adc117453ea3417d1badc3727c894b99d2bef) removed three manifests. Its file history shows `crpier.turnbell` became `crpier.notifications` and the detection code from `crpier.cachemiss` moved into `crpier.turnstats`. We found no successor for [Session naming](https://github.com/crpier/pi-roam-plugins/tree/0828f1c8779387457983b2412f7602d85b84524c/session-naming) (`crpier.session-naming`).
- **Discovery.** We repeated repository, topic, README, publisher and fork searches, revisited the three directories and inspected trees in 350 additional public repositories, including 167 forks. The four newly listed repositories contributed `badlogic.mac-cu`, `jbly.codexmeter`, `condensed-milk-pi.vcc` and `quangthai.browser`. The last is a browser fork with its own manifest name.
- **Evidence and limits.** For all 73 new or updated entries we checked the pinned folder, manifest, matching Roam maker (`plugin.ts`, or `contract.ts` for `lihui.workbench`) and a server, web or worker facet anonymously. Code searches covered the Roam and P4 imports, schema, package and facets. Totals shifted and several searches hit GitHub’s 1,000-result cap; we repeated the maker search excluding six large repositories. Three lead trees returned HTTP 409 and `Yoliani/pi-roam-claude-code` returned 404. Rate-limited folder checks succeeded on retry.

## First refresh · 2026-12-26 UTC

**923 community names in 407 repositories**, up from 890 in 399 at `a6a0cd2`. We added 25 siblings in eight known repositories and eight plugins from newly listed repositories. The separate collections still have 44 built-ins and nine P4 targets.

- **Coverage.** We reopened all 943 previous GitHub folder links anonymously and matched the pinned `plugin.json` names and titles. We checked the public default branches and recursive trees of all 406 source repositories across the three collections. In 49 repositories the head differed from the previous pin. We compared old and new trees, checked implementations at the current revisions and refreshed 54 existing community pins for source changes. We kept earlier pins where a newer repository commit alone did not warrant a change.
- **Discovery.** We repeated name, description, topic, README, publisher and fork searches, including recent pushes and new repositories. We revisited the three directories and searched code for the Roam and P4 imports, manifest schema, package dependency and server facets. We inspected recursive trees in 295 additional public repositories, including 123 flagged as forks. Finds ranged from eight `oddship` connectors and seven `jalco` plugins to `local.mistralvibe` under `Mohammed-Ashour/fresh_start` and `ulvestuen.swarm` under `ulvestuen/pi-kit/roam`.
- **Identity.** The `gdezan/pi-gd` history confirms that [Commits](https://github.com/gdezan/pi-gd/tree/f95f438087bbfabc8adfd4b40ea9fa1e72446996/roam/plugins/commits) became [Git](https://github.com/gdezan/pi-gd/tree/7749ed7eb38806b7cae81a97d282162a80a661f1/roam/plugins/gd-git): `gdezan.git` replaces `gdezan.commits`, not a second listing. [PepijnSenders’ GitHub plugin](https://github.com/PepijnSenders/pi-roam-plugins/tree/9fe38debd781c480f26e82edeb9c0afe678f204c/github) uses P4 but shares `atlas.github` with the listed Roam version from `jal-co/pi-roam-stuff`. We kept the current-package entry. We did not count suite copies such as `pc.memberframe` twice.
- **Evidence.** We checked all 44 direct children of the [upstream plugins directory](https://github.com/earendil-works/pi/tree/99807607b652a36197568751315ed14405b5c9d4/apps/roam/plugins) at the new revision. For all 132 new or updated rows (33 additions, one rename, 54 community pin updates and 44 built-ins) we opened the pinned folder and raw files anonymously and checked the exact manifest, API and purpose. The matching maker was in `plugin.ts` for 130, and `contract.ts` for `lihui.workbench`; `pi.translations` uses a `web.ts` facet.
- **Limits.** Import, schema and server searches reached GitHub’s 1,000-result ceiling; totals shifted during pagination. We repeated the maker search excluding six large repositories. Three lead pages had no identifiable head and `Yoliani/pi-roam-claude-code` returned 404. No listing was removed for a failed request. We left out test fixtures, the `nicabar.datastar` proof of concept and fork-only `pi.*` additions outside upstream.

## Baseline · 2026-12-25 UTC

The first pass (`1e41957`) found **890 community plugin names** in 399 public repositories, plus **44 built-ins** and **9 earlier P4 targets**. Each Source link identifies the repository, exact commit and folder containing `plugin.json`. To check a listing, start there rather than at today’s default branch.

### Where we looked

- GitHub repository searches included `"pi roam" in:name,description,readme`, `pi-roam in:name`, `topic:pi-roam`, `roam plugin in:name,description,topics`, `"@earendil-works/pi-roam" in:readme` and `"pi-roam" in:readme fork:true`. We also checked publishers including `badlogic`, `HazAT`, `rcarmo` and `earendil-works`.
- GitHub code search used `"@earendil-works/pi-roam/v1" filename:plugin.ts`, `"pi-roam-plugin.schema.json" filename:plugin.json`, `"@earendil-works/pi-roam" filename:package.json` and the older `"@earendil-works/p4/v1"` import. We repeated the API search excluding several large upstream copies so they would not crowd out smaller projects. A repository-style `is:public` qualifier returned misleading zeros in REST code search. We filtered the returned repository metadata for public candidates and checked the files without credentials.
- We followed repository links from [Pi Roam Directory](https://github.com/exomoon0/pi-roam-directory), [Awesome Pi Roam Plugins](https://github.com/Zhuocheng-Lang/awesome-pi-roam-plugins) and [Awesome Pi Roam](https://github.com/mikeyobrien/awesome-pi-roam). These were leads, not proof. We checked recursive trees for nested plugins, including in suites, mixed CLI/Roam packages and dotfiles.
- The built-in list comes from immediate children of [apps/roam/plugins at the inspected revision](https://github.com/earendil-works/pi/tree/0c50accd938800fe941538d0ba5caec73be183a5/apps/roam/plugins), not from a local installation. See also the upstream [authoring guide](https://github.com/earendil-works/pi/blob/0c50accd938800fe941538d0ba5caec73be183a5/apps/roam/docs/writing-plugins.md).

### What counted

For each of the 943 rows we matched the pinned GitHub tree, public raw manifest `name` and `title`, and a source file at that revision importing the Roam API (or P4 in its own collection). The check found the matching `plugin("name")` declaration in 908 `plugin.ts` and 21 `src/plugin.ts` files. For the other 14 it found API use in seven `server.ts`, five `web.tsx`, one `web.ts` and one `contract.ts`. For example, [Translations](https://github.com/earendil-works/pi/tree/0c50accd938800fe941538d0ba5caec73be183a5/apps/roam/plugins/translations) contributes a web facet without a `plugin.ts`. A schema URL or package dependency alone was not enough.

We summarized the intended purpose in English, not measured behavior. We excluded unrelated Pi CLI extensions, registry-only packages, test fixtures, starter examples and repositories without inspectable public source.

### Counting and blind spots

We counted one row per manifest name, not per release, repository, fork or translated README. We preferred upstream implementations but allowed forks with new names. Identical titles can represent different plugins. Conversely, different projects sometimes claim the same name. The catalog picks one source per name, not a judgment about ownership. Other implementations found include [automations](https://github.com/irfansofyana/my-pi-roam/tree/5eb382dd7eca86edd07ad80bc5f28173bd2423f5/plugins/automations), [local.memory](https://github.com/davidgasquez/dotfiles/tree/262396ade3740093b9b312cdde42aa9615cf5e16/modules/agents/pi-roam/plugins/memory), [local.web](https://github.com/davidgasquez/dotfiles/tree/262396ade3740093b9b312cdde42aa9615cf5e16/modules/agents/pi-roam/plugins/web), [local.usage](https://github.com/huaxel/dotfiles/tree/fb73bdaf299983b3c650a96a8688f2204811accd/config/pi/plugins/usage) and [roam.secrets](https://github.com/haytham818/pi-roam-plugins/tree/2da21fd7fa2e6fdeafb56a1b60873519621dc6bc/packages/roam-secrets). Check the publisher before relying on an ID.

GitHub search is capped and index-dependent. Results changed during pagination, code search hit rate limits, and some leads were empty, unavailable or had truncated trees. New repositories, unindexed forks, non-default branches and unusual layouts may be missing. A pin can outlive a rename but not necessarily a deletion. Listings do not certify maintenance, compatibility or safety.
