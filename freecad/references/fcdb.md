# fcdb.py reference

Docs: ~2,100 wiki pages in `docs/<version>/*.md`, indexed in `index.db` (SQLite FTS5, git-ignored, auto-builds on first query).

- `search <words> [-n N] [--page "Base API"] [-v 26.3]`, `read <file> -l A-B`, `list --like X`
- `version`: finds FreeCADCmd, compares to docs versions (override with env `FREECADCMD`)
- `check <Symbol> ...`: confirms symbols exist in the installed build
- `build [--rebuild]`: incremental by mtime; `--rebuild` after changing chunking/schema/tokenizer
- `write <title>` (stdin), `update <title> --find X --replace Y`, `delete <title>`, `index <file>`: auto-reindex; run explicit `build` after manual file edits
- `fetch [-v <ver>]`: download English wiki pages (User_hub, FreeCAD_API, Base_API, Category:User_Documentation, Category:Poweruser_Documentation) into `docs/<ver>/`; use if `docs/` is empty
- `stats`, `sql "SELECT ..."`, `-h`
