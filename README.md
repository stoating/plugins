# stoating/plugins

A plugin marketplace cataloging all of stoating's plugins and skills for AI coding agents. It works with Claude Code, GitHub Copilot CLI and Codex CLI:

- `.claude-plugin/marketplace.json` is the catalog for Claude Code ([marketplace format](https://code.claude.com/docs/en/plugin-marketplaces)) and GitHub Copilot CLI, which reads the same file;
- `.agents/plugins/marketplace.json` is the same catalog for Codex CLI.

Both list the same plugins under the same marketplace name, `stoating`, so a plugin installs as `<plugin>@stoating` everywhere. Each plugin lives in its own repository; the catalogs only point at them.

---

## Installation

Add the marketplace once, then install any plugin from it.

### Claude Code

```
/plugin marketplace add stoating/plugins
/plugin install <plugin>@stoating
```

To update the catalog later: `/plugin marketplace update stoating`.

### GitHub Copilot CLI

```
copilot plugin marketplace add stoating/plugins
copilot plugin install <plugin>@stoating
```

To update the catalog later: `copilot plugin marketplace update stoating`.

### Codex CLI

```
codex plugin marketplace add stoating/plugins
codex plugin add <plugin>@stoating
```

Or pick plugins from `/plugins` inside Codex. Start a new session afterwards so the skills are loaded. To update the catalog later: `codex plugin marketplace upgrade stoating`.

### Gemini CLI

Gemini CLI has no marketplaces: it installs extensions straight from a repository, for plugins whose repository is a Gemini extension (see the table below).

---

## Available plugins

| Plugin | Install as | Description |
|--------|------------|-------------|
| `polylith` | `polylith@stoating` | Clojure Polylith skill — components, bases, projects, interfaces, poly commands, workspace configuration, profiles, incremental testing, and setup. |
| `aero` | `aero@stoating` | Clojure Aero skill — read-config, tag literals (#env, #profile, #include, #ref, #or, #join, #merge), resolvers, profiles, extending with custom tags, and patterns for secrets, components, and schema validation. |
| `babashka` | `babashka@stoating` | Clojure Babashka skill — fast-starting bb scripts, bb.edn tasks, built-in namespaces, deps, pods, shell/process interop, CLIs, and SCI compatibility. |
| `clojure-mcp` | `clojure-mcp@stoating` | ClojureMCP skill — MCP server setup, CLI assistant and Claude Desktop integration, nREPL connection, tool profiles, config.edn, custom tools/prompts/resources, and troubleshooting. |
| `integrant` | `integrant@stoating` | Clojure Integrant skill — data-driven application architecture, init-key, halt-key!, suspend/resume, refs, refsets, composite keys, derived keywords, profiles, vars, expand-key, and REPL workflow. |
| `flow-storm` | `flow-storm@stoating` | Clojure FlowStorm skill - ClojureStorm setup, vanilla tracing, ClojureScript/shadow debugging, instrumentation controls, data windows, nREPL outputs, remote debugging, and trace limits. |
| `hiccup` | `hiccup@stoating` | Clojure Hiccup skill - HTML-as-data syntax, hiccup2.core rendering, escaping, raw HTML, render modes, page/form helpers, and safe server-side HTML generation. |
| `malli` | `malli@stoating` | Clojure Malli skill - data-driven schemas, validation, explain/humanize, coercion, transformers, generators, function schemas, registries, JSON Schema, Swagger, and CLJS usage. |
| `portal` | `portal@stoating` | Clojure Portal skill — tap-driven data inspection, portal.api, viewers, datafy/nav, nREPL middleware, remote clients, CLI usage, and editor launchers. |
| `reagent` | `reagent@stoating` | ClojureScript Reagent skill — Hiccup components, ratoms, reactions, rendering roots, React interop, hooks, compiler options, SSR, controlled inputs, and React 19 setup. |
| `replicant` | `replicant@stoating` | Clojure Replicant skill — data-driven DOM and string rendering, hiccup syntax, aliases, event handlers, life-cycle hooks, CSS transitions, and node memory. |
| `reitit` | `reitit@stoating` | Clojure/ClojureScript Reitit skill — route syntax, Ring router, middleware, coercion (malli/spec/schema), OpenAPI/Swagger docs, frontend browser routing, and interceptors. |
| `shadow-cljs` | `shadow-cljs@stoating` | ClojureScript shadow-cljs skill - project setup, shadow-cljs.edn builds, targets, watch/release commands, dev-http, REPLs, npm interop, testing, and troubleshooting. |
| `clojure` | `clojure@stoating` | Clojure style guide skill — formatting, naming, idiomatic patterns, namespace organization, functions, macros, documentation, and testing conventions. |
| `datomic` | `datomic@stoating` | Clojure Datomic skill — Datomic Local/Pro/Cloud setup, schema and data modeling, transactions, query and pull, Client/Peer/Local APIs, Datomic Cloud Ions, analytics, operations, and best practices. |
| `dataspex` | `dataspex@stoating` | Clojure Dataspex skill — point-and-click data browser, inspect/uninspect API, atoms, taps, Datascript/Datomic/Datalevin/Datahike connections, browser extension, remote server, and custom rendering protocols (IRenderInline, IRenderDictionary, IRenderTable, IRenderSource, IRenderHiccup, IPrefersView, IDiffable). |
| `nexus` | `nexus@stoating` | Clojure Nexus skill — zero-dependency action dispatch, actions/effects/placeholders, system->state, batching, async effects, nexus.registry, interceptors, fail-fast strategy, and Dataspex action-log integration. |
| `portfolio` | `portfolio@stoating` | ClojureScript Portfolio skill — defscene, framework adapters (Reagent/React/Replicant/Rum/Dumdom), shadow-cljs :portfolio target, scene organization, UI customization (background/viewport/grid/CSS), tap> REPL usage, and disabling in production. |
| `cheshire` | `cheshire@stoating` | Clojure Cheshire skill — JSON/SMILE/CBOR encoding and decoding, generate-string, parse-string, custom encoders, JSONable protocol, factory configuration, lazy parsing, and anti-patterns. |
| `ring` | `ring@stoating` | Clojure Ring skill — Ring spec, handlers, middleware, request/response maps, Jetty adapter, WebSockets, sessions, cookies, params, async handlers, and anti-patterns. |
| `bucket` | `bucket@stoating` | Clojure Bucket skill — find where buckets help in a codebase, plan the adoption, add them, then test and monitor the result: grab, pass, gather, recover, check, spill, wrap, funnel!/fill, and exporting logs, errors and traces (JSON lines, ECS, OpenTelemetry). |

---

## Individual plugin repositories

Most plugins are also available as a standalone single-plugin marketplace for Claude Code from their own repository:

| Plugin | Repository | Standalone install |
|--------|------------|--------------------|
| `polylith` | [stoating/clojure-polylith-skill](https://github.com/stoating/clojure-polylith-skill) | `/plugin marketplace add stoating/clojure-polylith-skill` then `/plugin install polylith@clojure-polylith-skill` |
| `aero` | [stoating/clojure-aero-skill](https://github.com/stoating/clojure-aero-skill) | `/plugin marketplace add stoating/clojure-aero-skill` then `/plugin install aero@clojure-aero-skill` |
| `babashka` | [stoating/clojure-babashka-skill](https://github.com/stoating/clojure-babashka-skill) | `/plugin marketplace add stoating/clojure-babashka-skill` then `/plugin install babashka@clojure-babashka-skill` |
| `clojure-mcp` | [stoating/clojure-clojure-mcp-skill](https://github.com/stoating/clojure-clojure-mcp-skill) | `/plugin marketplace add stoating/clojure-clojure-mcp-skill` then `/plugin install clojure-mcp@clojure-clojure-mcp-skill` |
| `integrant` | [stoating/clojure-integrant-skill](https://github.com/stoating/clojure-integrant-skill) | `/plugin marketplace add stoating/clojure-integrant-skill` then `/plugin install integrant@clojure-integrant-skill` |
| `flow-storm` | [stoating/clojure-flow-storm-skill](https://github.com/stoating/clojure-flow-storm-skill) | `/plugin marketplace add stoating/clojure-flow-storm-skill` then `/plugin install flow-storm@clojure-flow-storm-skill` |
| `hiccup` | [stoating/clojure-hiccup-skill](https://github.com/stoating/clojure-hiccup-skill) | `/plugin marketplace add stoating/clojure-hiccup-skill` then `/plugin install hiccup@clojure-hiccup-skill` |
| `malli` | [stoating/clojure-malli-skill](https://github.com/stoating/clojure-malli-skill) | `/plugin marketplace add stoating/clojure-malli-skill` then `/plugin install malli@clojure-malli-skill` |
| `portal` | [stoating/clojure-portal-skill](https://github.com/stoating/clojure-portal-skill) | `/plugin marketplace add stoating/clojure-portal-skill` then `/plugin install portal@clojure-portal-skill` |
| `reagent` | [stoating/clojure-reagent-skill](https://github.com/stoating/clojure-reagent-skill) | `/plugin marketplace add stoating/clojure-reagent-skill` then `/plugin install reagent@clojure-reagent-skill` |
| `replicant` | [stoating/clojure-replicant-skill](https://github.com/stoating/clojure-replicant-skill) | `/plugin marketplace add stoating/clojure-replicant-skill` then `/plugin install replicant@clojure-replicant-skill` |
| `reitit` | [stoating/clojure-reitit-skill](https://github.com/stoating/clojure-reitit-skill) | `/plugin marketplace add stoating/clojure-reitit-skill` then `/plugin install reitit@clojure-reitit-skill` |
| `shadow-cljs` | [stoating/clojure-shadow-cljs-skill](https://github.com/stoating/clojure-shadow-cljs-skill) | `/plugin marketplace add stoating/clojure-shadow-cljs-skill` then `/plugin install shadow-cljs@clojure-shadow-cljs-skill` |
| `clojure` | [stoating/clojure-clojure-skill](https://github.com/stoating/clojure-clojure-skill) | `/plugin marketplace add stoating/clojure-clojure-skill` then `/plugin install clojure@clojure-clojure-skill` |
| `datomic` | [stoating/clojure-datomic-skill](https://github.com/stoating/clojure-datomic-skill) | `/plugin marketplace add stoating/clojure-datomic-skill` then `/plugin install datomic@clojure-datomic-skill` |
| `dataspex` | [stoating/clojure-dataspex-skill](https://github.com/stoating/clojure-dataspex-skill) | `/plugin marketplace add stoating/clojure-dataspex-skill` then `/plugin install dataspex@clojure-dataspex-skill` |
| `nexus` | [stoating/clojure-nexus-skill](https://github.com/stoating/clojure-nexus-skill) | `/plugin marketplace add stoating/clojure-nexus-skill` then `/plugin install nexus@clojure-nexus-skill` |
| `portfolio` | [stoating/clojure-portfolio-skill](https://github.com/stoating/clojure-portfolio-skill) | `/plugin marketplace add stoating/clojure-portfolio-skill` then `/plugin install portfolio@clojure-portfolio-skill` |
| `cheshire` | [stoating/clojure-cheshire-skill](https://github.com/stoating/clojure-cheshire-skill) | `/plugin marketplace add stoating/clojure-cheshire-skill` then `/plugin install cheshire@clojure-cheshire-skill` |
| `ring` | [stoating/clojure-ring-skill](https://github.com/stoating/clojure-ring-skill) | `/plugin marketplace add stoating/clojure-ring-skill` then `/plugin install ring@clojure-ring-skill` |
| `bucket` | [stoating/clojure-bucket-skill](https://github.com/stoating/clojure-bucket-skill) | Only through this marketplace (Gemini CLI: `gemini extensions install https://github.com/stoating/clojure-bucket-skill`) |

---

## Maintaining the marketplace

The marketplace has two catalogs that must list the same plugins:

| File | Read by | How it changes |
|------|---------|----------------|
| `.claude-plugin/marketplace.json` | Claude Code, GitHub Copilot CLI | edited by hand: **the only catalog to edit** |
| `.agents/plugins/marketplace.json` | Codex CLI | generated from the one above by `scripts/sync_marketplaces.py`: never edit it by hand |

### Adding, changing or removing a plugin

1. Edit `.claude-plugin/marketplace.json`: add, change or remove the plugin's entry. Every entry needs a `github` source (`{"source": "github", "repo": "<owner>/<repo>"}`). The script stops with an error on any other kind of source, because it can't turn it into a Codex entry.
2. Regenerate the Codex catalog:
   ```
   python3 scripts/sync_marketplaces.py
   ```
3. Update the tables in this README: "Available plugins", and "Individual plugin repositories" when the plugin's repository is a marketplace of its own.
4. Commit both catalogs and the README together.

Before pushing, you can run the same check as CI:

```
python3 scripts/sync_marketplaces.py --check
```

The script needs only Python 3, with no packages to install.

### The check in CI

The `Check marketplaces` workflow (`.github/workflows/check-marketplaces.yml`) runs `python3 scripts/sync_marketplaces.py --check` on `ubuntu-latest` for every push to `main` and every pull request. It fails when the committed Codex catalog differs from what the script generates from the Claude Code catalog, which means one of these happened:

- the Claude Code catalog was edited, but the script wasn't run afterwards;
- the Codex catalog was edited by hand;
- the script itself changed (for example its policy or category defaults), and the catalog wasn't regenerated.

The workflow log shows the difference between the committed and the expected file. To fix it, run `python3 scripts/sync_marketplaces.py` and commit the result. Don't hand-edit the Codex catalog to match: the next regeneration would overwrite it.

### Things the check doesn't cover

- **The README tables** are not checked: keep them in step by hand (step 3 above).
- **The plugin repositories themselves** are not checked: each must exist, be public, have `main` as its default branch (the Codex entries ask for `ref` `main`), and contain a plugin manifest (`.claude-plugin/plugin.json`). Codex also reads `.codex-plugin/plugin.json` when a repository has one, and otherwise shows the plugin's version as `local`.
- **Settings Codex adds per plugin** (`policy`, `category`) are the same for every plugin, set at the top of `scripts/sync_marketplaces.py`. To change one for all plugins, change it there and regenerate.
