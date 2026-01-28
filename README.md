# url2v
Util for quickly adding url form open browser into config.
It copies url from open browser page, reads url from last clipboard, adds to rule, reloads app and browser page.
I'm suggesting to make backup/copy of `guiNDB.db`.

# Usage
- (Unnecessary) For quick keyboard shortcut - Download [Ahk util](https://www.autohotkey.com/), run `vadd.ahk` open any webpage and press `Ctrl+Alt+V`
- Install libraries `pip install requirements.txt`
- get `your_table_id` in program's folder `guiConfigs` dir inside of `guiNDB.db` (you might need [SQLiteStudio](https://github.com/pawelsalawa/sqlitestudio/releases) or some website to see tables), search for `RoutingItem` table and find your prefered set of rules and create `TARGET_DOMAIN` (ex: `chatgpt.com`), this app will use it for search where to add new ones
- In app `Settings > Routing Settings` enter/create your table, inside enter/create rule where you want to add urls
- (Necessary!) Create `.env` file for configuration (you can change REFRESH_COUNT):
```
DB_PATH=D:\your_full_program_path\guiConfigs\guiNDB.db
ROW_ID=your_table_id
V2RAYN_EXE=D:\your_full_program_path\v2rayN.exe
TARGET_DOMAIN=chatgpt.com
REFRESH_COUNT=3
```