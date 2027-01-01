# Harper language plugins

An unofficial list of language plugins for [Harper](https://github.com/Automattic/harper), the offline grammar and spell checker.

The plugins work with builds of Harper that have the language plugin framework ([Dronakurl/harper](https://github.com/Dronakurl/harper), branch `feature/language-plugins`). The official Harper does not load them yet. Each plugin is made and released by its own project. Nobody reviews a plugin before it appears here.

## The plugins

<!-- list:start -->
| Language | Project | Download | Licence | Released | Reviewed by a native speaker |
|---|---|---|---|---|---|
| `de` | [Dronakurl/harper-german](https://github.com/Dronakurl/harper-german)<br>German for harper: spelling, grammar and style checking as a WebAssembly plugin (plugin system is work in progress) | [harper-de.wasm](https://github.com/Dronakurl/harper-german/releases/download/latest/harper-de.wasm) (46 MB), [sha256](https://github.com/Dronakurl/harper-german/releases/download/latest/harper-de.wasm.sha256) | Apache-2.0 | 2026-10-17<br>latest | not stated |
| `es` | [PolyglotOpenstreetmap/harper-es](https://github.com/PolyglotOpenstreetmap/harper-es)<br>Spanish version of Harper spelling and grammar checker | [harper-es.wasm](https://github.com/PolyglotOpenstreetmap/harper-es/releases/download/plugin-v0.1.0/harper-es.wasm) (44 MB), [sha256](https://github.com/PolyglotOpenstreetmap/harper-es/releases/download/plugin-v0.1.0/harper-es.wasm.sha256) | Apache-2.0 (see LICENSE-APACHE-2.0, LICENSE-CC-BY-SA-4.0, LICENSE-MPL-1.1) | 2026-12-26<br>plugin-v0.1.0 | not stated |
| `fr` | [PolyglotOpenstreetmap/harper-fr](https://github.com/PolyglotOpenstreetmap/harper-fr)<br>French implementation of Harper spelling and grammar checker | [harper-fr.wasm](https://github.com/PolyglotOpenstreetmap/harper-fr/releases/download/plugin-v0.1.0/harper-fr.wasm) (31 MB), [sha256](https://github.com/PolyglotOpenstreetmap/harper-fr/releases/download/plugin-v0.1.0/harper-fr.wasm.sha256) | Apache-2.0 (see LICENSE-APACHE-2.0, LICENSE-CC-BY-SA-4.0, LICENSE-MPL-2.0) | 2026-12-26<br>plugin-v0.1.0 | not stated |
| `it` | [PolyglotOpenstreetmap/harper-it](https://github.com/PolyglotOpenstreetmap/harper-it)<br>Italian version of Harper spelling and grammar checker | [harper-it.wasm](https://github.com/PolyglotOpenstreetmap/harper-it/releases/download/plugin-v0.1.0/harper-it.wasm) (38 MB), [sha256](https://github.com/PolyglotOpenstreetmap/harper-it/releases/download/plugin-v0.1.0/harper-it.wasm.sha256) | Apache-2.0 (see LICENSE-APACHE-2.0, LICENSE-CC-BY-SA-4.0, LICENSE-GPL-3.0) | 2026-12-26<br>plugin-v0.1.0 | not stated |
| `nl` | [PolyglotOpenstreetmap/harper-nl](https://github.com/PolyglotOpenstreetmap/harper-nl)<br>Dutch implementation of Harper spell and grammar checker | [harper-nl.wasm](https://github.com/PolyglotOpenstreetmap/harper-nl/releases/download/plugin-v0.1.0/harper-nl.wasm) (27 MB), [sha256](https://github.com/PolyglotOpenstreetmap/harper-nl/releases/download/plugin-v0.1.0/harper-nl.wasm.sha256) | Apache-2.0 (see LICENSE-APACHE-2.0, LICENSE-CC-BY-SA-4.0, LICENSE-OPENTAAL.txt) | 2026-12-26<br>plugin-v0.1.0 | not stated |
| `pt` | [PolyglotOpenstreetmap/harper-pt](https://github.com/PolyglotOpenstreetmap/harper-pt)<br>Portuguese version of Harper | [harper-pt.wasm](https://github.com/PolyglotOpenstreetmap/harper-pt/releases/download/plugin-v0.1.0/harper-pt.wasm) (10 MB), [sha256](https://github.com/PolyglotOpenstreetmap/harper-pt/releases/download/plugin-v0.1.0/harper-pt.wasm.sha256) | Apache-2.0 (see LICENSE-APACHE-2.0, LICENSE-CC-BY-SA-4.0, LICENSE-MPL-1.1) | 2026-12-26<br>plugin-v0.1.0 | not stated |
| `sk` | [sk-spell/harper-sk](https://github.com/sk-spell/harper-sk)<br>Slovak dictionary data for Harper, the offline grammar and spell checker | [harper-sk.wasm](https://github.com/sk-spell/harper-sk/releases/download/plugin-v0.6.0/harper-sk.wasm) (10 MB), [sha256](https://github.com/sk-spell/harper-sk/releases/download/plugin-v0.6.0/harper-sk.wasm.sha256) | Apache-2.0 | 2027-01-01<br>plugin-v0.6.0 | not stated |
| `uk` | [PolyglotOpenstreetmap/harper-uk](https://github.com/PolyglotOpenstreetmap/harper-uk)<br>Ukrainian version of Harper spelling and grammar checker | [harper-uk.wasm](https://github.com/PolyglotOpenstreetmap/harper-uk/releases/download/plugin-v0.1.0/harper-uk.wasm) (10 MB), [sha256](https://github.com/PolyglotOpenstreetmap/harper-uk/releases/download/plugin-v0.1.0/harper-uk.wasm.sha256) | Apache-2.0 (see LICENSE-APACHE-2.0, LICENSE-CC-BY-SA-4.0, LICENSE-MPL-1.1) | 2026-12-26<br>plugin-v0.1.0 | not stated |

8 plugins. Repositories with the topic that are not listed: none.
<!-- list:end -->

The same list is in [`plugins.json`](plugins.json).

## How to use a plugin

Download the `.wasm` file and add it in the settings of your Harper tool. The tools never download a plugin themselves. You can check the file against the `sha256` next to it.

## How to get a plugin listed

The list builds itself once a day. A plugin appears when:

- its repository on GitHub has the topic `harper-language-plugin`,
- the latest release has the files `harper-<language>.wasm` and `harper-<language>.wasm.sha256`,
- the repository states its licence.

If the description of the repository says that the rules were reviewed by a native speaker, the list shows it. To leave the list, remove the topic.

The conditions were discussed in [Dronakurl/harper#172](https://github.com/Dronakurl/harper/issues/172). How to write a plugin is described in the [language plugins guide](https://github.com/Dronakurl/harper/blob/feature/language-plugins/docs/integrations/language-plugins.md).

## Changes of the plugin interface

The plugin interface is still changing, so backward compatibility is not promised. Before a change that breaks existing plugins, an issue will be opened in this repository.

## This repository

The list is built by [`build_list.py`](build_list.py), which only reads public data from GitHub. The repository lives in `sk-spell` for now and is meant to move to a neutral organization later. It is not affiliated with Automattic.
