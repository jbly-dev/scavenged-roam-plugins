[← Browse the index](README.md)

# Search record · 2026-12-25 UTC

This is a source snapshot, not an installation registry. The first pass found **890 community plugin names** in 399 public repositories, plus **44 built-ins** and **9 earlier P4 targets**. Each Source link identifies the repository, exact commit and folder containing `plugin.json`. To check a listing, start there rather than at today’s default branch.

## Where we looked

- GitHub repository searches included `"pi roam" in:name,description,readme`, `pi-roam in:name`, `topic:pi-roam`, `roam plugin in:name,description,topics`, `"@earendil-works/pi-roam" in:readme` and `"pi-roam" in:readme fork:true`. We also checked publishers including `badlogic`, `HazAT`, `rcarmo` and `earendil-works`.
- GitHub code search used `"@earendil-works/pi-roam/v1" filename:plugin.ts`, `"pi-roam-plugin.schema.json" filename:plugin.json`, `"@earendil-works/pi-roam" filename:package.json` and the older `"@earendil-works/p4/v1"` import. We repeated the API search excluding several large upstream copies so they would not crowd out smaller projects. A repository-style `is:public` qualifier returned misleading zeros in REST code search. We filtered the returned repository metadata for public candidates and checked the files without credentials.
- We followed repository links from [Pi Roam Directory](https://github.com/exomoon0/pi-roam-directory), [Awesome Pi Roam Plugins](https://github.com/Zhuocheng-Lang/awesome-pi-roam-plugins) and [Awesome Pi Roam](https://github.com/mikeyobrien/awesome-pi-roam). These were leads, not proof. We checked recursive trees for nested plugins, including in suites, mixed CLI/Roam packages and dotfiles.
- The built-in list comes from immediate children of [apps/roam/plugins at the inspected revision](https://github.com/earendil-works/pi/tree/0c50accd938800fe941538d0ba5caec73be183a5/apps/roam/plugins), not from a local installation. See also the upstream [authoring guide](https://github.com/earendil-works/pi/blob/0c50accd938800fe941538d0ba5caec73be183a5/apps/roam/docs/writing-plugins.md).

## What counted

For each of the 943 rows we matched the pinned GitHub tree, public raw manifest `name` and `title`, and a source file at that revision importing the Roam API (or P4 in its own collection). The check found the matching `plugin("name")` declaration in 908 `plugin.ts` and 21 `src/plugin.ts` files. For the other 14 it found API use in seven `server.ts`, five `web.tsx`, one `web.ts` and one `contract.ts`. For example, [Translations](https://github.com/earendil-works/pi/tree/0c50accd938800fe941538d0ba5caec73be183a5/apps/roam/plugins/translations) contributes a web facet without a `plugin.ts`. A schema URL or package dependency alone was not enough.

We summarized the intended purpose in English, not measured behavior. We excluded unrelated Pi CLI extensions, registry-only packages, test fixtures, starter examples and repositories without inspectable public source. No plugin was installed or run.

## Counting and blind spots

One row per manifest name, not per release, repository, fork or translated README. Prefer the upstream implementation; a fork can contribute a new name. Identical titles can represent different plugins. Conversely, different projects sometimes claim the same name. The catalog picks one source per name, not a judgment about ownership. Other implementations found include [automations](https://github.com/irfansofyana/my-pi-roam/tree/5eb382dd7eca86edd07ad80bc5f28173bd2423f5/plugins/automations), [local.memory](https://github.com/davidgasquez/dotfiles/tree/262396ade3740093b9b312cdde42aa9615cf5e16/modules/agents/pi-roam/plugins/memory), [local.web](https://github.com/davidgasquez/dotfiles/tree/262396ade3740093b9b312cdde42aa9615cf5e16/modules/agents/pi-roam/plugins/web), [local.usage](https://github.com/huaxel/dotfiles/tree/fb73bdaf299983b3c650a96a8688f2204811accd/config/pi/plugins/usage) and [roam.secrets](https://github.com/haytham818/pi-roam-plugins/tree/2da21fd7fa2e6fdeafb56a1b60873519621dc6bc/packages/roam-secrets). Check the publisher before relying on an ID.

GitHub search is capped and index-dependent. Results changed during pagination, code search hit rate limits, and some leads were empty, unavailable or had truncated trees. New repositories, unindexed forks, non-default branches and unusual layouts may be missing. A pin can outlive a rename but not necessarily a deletion. Listings do not certify maintenance, compatibility or safety.
