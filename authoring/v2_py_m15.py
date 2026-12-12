# Python Module 15: data engineering. Executed inside v2_python.py.
MOD[0] = 'py-m15'
NP = ('numpy',)
PD = ('numpy', 'pandas')

CONCEPTS.update({
    'py.numpy': 'NumPy arrays and vectorised maths',
    'py.numpy-mask': 'aggregates and boolean masks',
    'py.pandas': 'pandas DataFrames',
    'py.pandas-filter': 'selecting and filtering rows',
    'py.groupby': 'groupby and aggregation',
    'py.clean': 'cleaning data: missing values and types',
    'py.pipeline': 'validated data pipelines',
})

LAPS_DF = 'df = pd.DataFrame({"driver": ["Ava", "Sam", "Ava", "Sam", "Lee"], "secs": [58, 57, 60, 59, 63]})'

# ---------------------------------------------------------------- 1
lesson(1, 'NumPy arrays', 15, ['py.numpy'], [
    teach('Fast maths on whole lists', '''
        **NumPy** stores numbers in **arrays**: compact blocks of memory that do maths on every element at once, in fast C code.

        ```python
        import numpy as np
        a = np.array([58, 61, 57])
        print(a + 1)        # [59 62 58]
        ```

        No loop needed. This is called **vectorised** maths, and it's 10–100× faster than Python loops on big data.
    '''),
    read('Element-wise maths', [
        line('import numpy as np', 'The universal alias.'),
        line('kmh = np.array([100, 150, 200])', ''),
        line('ms = kmh / 3.6', 'Divides every element.'),
        line('print(ms.round(1).tolist())', '`.round(1)` rounds; `.tolist()` turns it into a normal list for printing.', ('What does this show?', ['`[27.8, 41.7, 55.6]`', '`[100, 150, 200]`'], 0, '')),
    ], output='[27.8, 41.7, 55.6]'),
    teach('Two arrays at once', '''
        Arrays of the same length combine element by element:

        ```python
        hp = np.array([255, 205, 320])
        kg = np.array([1300, 1200, 1500])
        ratio = hp / kg
        ```

        `arr.shape` gives the size, `arr.dtype` the element type. Arrays hold **one** type, unlike lists.
    '''),
    read('Combining arrays', [
        line('import numpy as np', ''),
        line('hp = np.array([255, 205, 320])', ''),
        line('kg = np.array([1300, 1200, 1500])', ''),
        line('print((hp * 1000 // kg).tolist())', 'hp per tonne, element by element.', ('What does this show?', ['`[196, 170, 213]`', '`[255, 205, 320]`'], 0, '')),
        line('print(hp.shape)', 'A tuple of sizes.'),
    ], output='[196, 170, 213]\n(3,)'),
    quiz(
        ('What does `np.array([1, 2]) * 3` give?', ['`[1, 2, 1, 2, 1, 2]`', '`[3, 6]`'], 1, 'Arrays multiply element-wise; lists would repeat.'),
        ('Why are NumPy arrays fast?', ['They use C under the hood and skip Python loops', 'They use less RAM only'], 0, ''),
    ),
    typealong('Lap deltas', '''
        We'll compare two drivers' sector times with arrays:

        ```
        [0.4, -0.2, 0.3]
        0.5
        ```
    ''', ['py.numpy', 'py.import', 'py.variable', 'py.math', 'py.print'], [
        bwalk('Import `numpy as np`; store `[21.4, 19.8, 17.9]` in `ava` and `[21.0, 20.0, 17.6]` in `sam` as arrays', '', '',
              'import numpy as np\nava = np.array([21.4, 19.8, 17.9])\nsam = np.array([21.0, 20.0, 17.6])', '', [probe('arrays', 'ava.tolist()', '[21.4, 19.8, 17.9]', 'Create both arrays.')]),
        bwalk('Store `ava - sam` in `delta` and show it rounded to 1 decimal as a list', '', '', 'delta = ava - sam\nprint(delta.round(1).tolist())', '', [out('delta', '[0.4, -0.2, 0.3]')]),
        bwalk('Show the total gap, `delta.sum()`, rounded to 1 decimal', '', '`float(...)` makes it a plain number.', 'print(round(float(delta.sum()), 1))', '', [out('both', '[0.4, -0.2, 0.3]\n0.5')]),
    ]),
    assignment('Unit conversion', '''
        Import `numpy as np`. Make an array of `[10, 20, 30]` miles and show it converted to km (× 1.6) as a list.
    ''', ['Shows `[16.0, 32.0, 48.0]`', 'Uses a NumPy array'],
        'import numpy as np\nmiles = np.array([10, 20, 30])\nprint((miles * 1.6).tolist())', ['py.numpy', 'py.import', 'py.variable', 'py.math', 'py.print'],
        [out('Shows `[16.0, 32.0, 48.0]`', '[16.0, 32.0, 48.0]'), pattern('Uses a NumPy array', r'np\.array\(', 'Create the array with `np.array`.')],
        ['Multiply the whole array at once.']),
], [('What is vectorised maths?', 'Operating on whole arrays at once instead of looping.')], NP)

# ---------------------------------------------------------------- 2
lesson(2, 'Aggregates and masks', 15, ['py.numpy-mask'], [
    teach('Summaries in one call', '''
        Arrays have built-in summaries: `.sum()`, `.mean()`, `.min()`, `.max()`, `.std()` (spread).

        ```python
        laps = np.array([58, 61, 57, 63])
        print(laps.mean())   # 59.75
        ```

        `.argmin()` gives the **index** of the smallest value: which lap was fastest.
    '''),
    read('Summaries', [
        line('import numpy as np', ''),
        line('laps = np.array([58, 61, 57, 63])', ''),
        line('print(float(laps.mean()))', ''),
        line('print(int(laps.argmin()))', 'Index of the minimum.', ('What does this show?', ['`57`', '`2`'], 1, 'The 57 is at index 2.')),
    ], output='59.75\n2'),
    teach('Boolean masks', '''
        A comparison on an array gives an array of True/False, a **mask**. Indexing with a mask keeps only the True positions:

        ```python
        fast = laps[laps < 60]
        ```

        `mask.sum()` counts the Trues (True counts as 1).
    '''),
    read('Filtering with a mask', [
        line('import numpy as np', ''),
        line('temps = np.array([88, 95, 110, 102, 90])', ''),
        line('hot = temps > 100', 'A mask.'),
        line('print(hot.tolist())', ''),
        line('print(temps[hot].tolist(), int(hot.sum()))', '', ('What does this show?', ['`[110, 102] 2`', '`[95, 110, 102] 3`'], 0, '')),
    ], output='[False, False, True, True, False]\n[110, 102] 2'),
    quiz(
        ('What does `arr[arr > 5]` give?', ['A True/False array', 'Only the elements greater than 5'], 1, ''),
        ('What does `argmax` return?', ['The largest value', 'The index of the largest value'], 1, ''),
    ),
    typealong('Session analysis', '''
        We'll analyse a session's lap times:

        ```
        59.5
        3
        [57, 58, 59]
        ```
    ''', ['py.numpy-mask', 'py.numpy', 'py.import', 'py.print'], [
        bwalk('Import numpy; store `[61, 57, 60, 58, 62, 59]` as array `laps`', '', '', 'import numpy as np\nlaps = np.array([61, 57, 60, 58, 62, 59])', '', [probe('laps', 'laps.tolist()', '[61, 57, 60, 58, 62, 59]', 'Create the array.')]),
        bwalk('Show the mean as a float', '', '', 'print(float(laps.mean()))', '', [out('mean', '59.5')]),
        bwalk('Count laps under 60 using a mask', '', '', 'print(int((laps < 60).sum()))', '', [out('count', '59.5\n3')]),
        bwalk('Show the under-60 laps, sorted, as a list', '`np.sort` returns a sorted copy.', '', 'print(np.sort(laps[laps < 60]).tolist())', '', [out('all', '59.5\n3\n[57, 58, 59]')]),
    ]),
    assignment('Overheat report', '''
        Import numpy. For temps `[92, 118, 101, 87, 125]`, show how many are over `100` (mask + sum), then the index of the hottest reading.
    ''', ['Shows `3` then `4`', 'Uses a mask'],
        'import numpy as np\ntemps = np.array([92, 118, 101, 87, 125])\nprint(int((temps > 100).sum()))\nprint(int(temps.argmax()))', ['py.numpy-mask', 'py.numpy', 'py.import', 'py.print'],
        [out('Shows `3` then `4`', '3\n4'), pattern('Uses a mask', r'temps\s*>\s*100', 'Build the mask with `temps > 100`.')],
        ['`argmax` gives the index.']),
], [('What is a boolean mask?', 'An array of True/False used to select elements.')], NP)

# ---------------------------------------------------------------- 3
lesson(3, 'pandas DataFrames', 15, ['py.pandas'], [
    teach('Tables in Python', '''
        **pandas** gives you the **DataFrame**: a table with named columns, like a spreadsheet you control with code.

        ```python
        import pandas as pd
        df = pd.DataFrame({"driver": ["Ava", "Sam"], "secs": [58, 57]})
        ```

        Each column is a **Series** (a NumPy array with labels). `df["secs"]` gets one column.
    '''),
    read('Building a DataFrame', [
        line('import pandas as pd', ''),
        line(LAPS_DF, 'Two columns, five rows.'),
        line('print(df.shape)', '(rows, columns).'),
        line('print(df["secs"].max())', '', ('What does this show?', ['`63`', '`57`'], 0, '')),
    ], output='(5, 2)\n63'),
    teach('New columns', '''
        Columns do vectorised maths like arrays. Assign to create one:

        ```python
        df["mins"] = df["secs"] / 60
        ```

        `pd.read_csv("laps.csv")` and `df.to_csv("out.csv", index=False)` load and save files. `df.head()` shows the first rows.
    '''),
    read('Computed column', [
        line('import pandas as pd', ''),
        line(LAPS_DF, ''),
        line('df["delta"] = df["secs"] - df["secs"].min()', 'Gap to the fastest lap.'),
        line('print(df["delta"].tolist())', '', ('What does this show?', ['`[1, 0, 3, 2, 6]`', '`[58, 57, 60, 59, 63]`'], 0, '')),
    ], output='[1, 0, 3, 2, 6]'),
    quiz(
        ('What is a DataFrame?', ['A chart', 'A table with named columns'], 1, ''),
        ('How do you add a column?', ['`df.add("x")`', '`df["x"] = ...`'], 1, ''),
    ),
    typealong('Parts table', '''
        We'll build a parts table, add a column with tax, and total it:

        ```
        [972.0, 324.0, 756.0]
        2052.0
        ```
    ''', ['py.pandas', 'py.import', 'py.dict', 'py.list', 'py.math', 'py.print'], [
        bwalk('Import `pandas as pd`; create `df` with `part` `["turbo", "seat", "wheels"]` and `price` `[900, 300, 700]`', '', '',
              'import pandas as pd\ndf = pd.DataFrame({"part": ["turbo", "seat", "wheels"], "price": [900, 300, 700]})', '', [probe('df', 'df.shape', '(3, 2)', 'Create the DataFrame.')]),
        bwalk('Add `with_tax` = `price * 1.08`, and show it as a list', '', '', 'df["with_tax"] = df["price"] * 1.08\nprint(df["with_tax"].round(2).tolist())', '',
              [out('taxed', '[972.0, 324.0, 756.0]')]),
        bwalk('Show the total of `with_tax`, rounded to 2 decimals', '', '', 'print(round(float(df["with_tax"].sum()), 2))', '', [out('total', '[972.0, 324.0, 756.0]\n2052.0')]),
    ]),
    assignment('Speed table', '''
        Import pandas. Make `df` with `car` `["RX-7", "S13"]` and `kmh` `[250, 230]`. Add `mph` = `kmh / 1.6` and show it as a list.
    ''', ['Shows `[156.25, 143.75]`', 'Uses a DataFrame column'],
        'import pandas as pd\ndf = pd.DataFrame({"car": ["RX-7", "S13"], "kmh": [250, 230]})\ndf["mph"] = df["kmh"] / 1.6\nprint(df["mph"].tolist())', ['py.pandas', 'py.import', 'py.dict', 'py.list', 'py.math', 'py.print'],
        [out('Shows `[156.25, 143.75]`', '[156.25, 143.75]'), pattern('Uses a DataFrame column', r'df\[\s*"mph"\s*\]\s*=', 'Create the `mph` column.')],
        ['Same shape as the parts table.']),
], [('What is a Series?', 'One labelled column of a DataFrame.')], PD)

# ---------------------------------------------------------------- 4
lesson(4, 'Filtering rows', 15, ['py.pandas-filter'], [
    teach('Masks on tables', '''
        Filter rows with a mask, the same idea as NumPy:

        ```python
        fast = df[df["secs"] < 60]
        ```

        Combine conditions with `&` (and) and `|` (or), with **brackets** around each part:

        ```python
        df[(df["driver"] == "Ava") & (df["secs"] < 60)]
        ```
    '''),
    read('Filtering', [
        line('import pandas as pd', ''),
        line(LAPS_DF, ''),
        line('ava = df[df["driver"] == "Ava"]', 'Only Ava\'s rows.'),
        line('print(ava["secs"].tolist())', ''),
        line('print(len(df[(df["secs"] < 60) & (df["driver"] != "Ava")]))', '', ('What does this show?', ['`2`', '`1`'], 0, 'Sam\'s 57 and 59 are both under 60.')),
    ], output='[58, 60]\n2'),
    teach('Selecting and sorting', '''
        - `df[["driver", "secs"]]`: pick several columns (note the double brackets).
        - `df.sort_values("secs")`: sort rows; `ascending=False` for biggest first.
        - `df.loc[row_filter, "col"]`: rows and a column together.

        `.iloc[0]` gets the first row by position.
    '''),
    read('Sort and pick', [
        line('import pandas as pd', ''),
        line(LAPS_DF, ''),
        line('best = df.sort_values("secs").iloc[0]', 'Fastest lap row.'),
        line('print(best["driver"], int(best["secs"]))', '', ('What does this show?', ['`Sam 57`', '`Lee 63`'], 0, '')),
    ], output='Sam 57'),
    quiz(
        ('Which combines two pandas conditions with "and"?', ['`and`', '`&` with brackets around each'], 1, ''),
        ('How do you sort biggest first?', ['`sort_values(..., ascending=False)`', '`sort_values(...).reverse()`'], 0, ''),
    ),
    typealong('Who was quick?', '''
        We'll filter and sort a results table:

        ```
        ['Sam', 'Ava', 'Sam']
        Lee 63
        ```
    ''', ['py.pandas-filter', 'py.pandas', 'py.import', 'py.print', 'py.string'], [
        bwalk('Import pandas and build `df` with drivers `["Ava","Sam","Ava","Sam","Lee"]` and secs `[58, 57, 60, 59, 63]`', '', '',
              'import pandas as pd\n' + LAPS_DF, '', [probe('df', 'df.shape', '(5, 2)', 'Build the DataFrame.')]),
        bwalk('Show the drivers of laps under 60 s, fastest first, as a list', 'Filter, then sort, then take a column.', '',
              'print(df[df["secs"] < 60].sort_values("secs")["driver"].tolist())', '', [out('quick', "['Sam', 'Ava', 'Sam']")]),
        bwalk('Show the driver and secs of the slowest lap', '', '', 'slow = df.sort_values("secs", ascending=False).iloc[0]\nprint(slow["driver"], int(slow["secs"]))', '',
              [out('both', "['Sam', 'Ava', 'Sam']\nLee 63")]),
    ]),
    assignment('Cheap parts', '''
        Import pandas. With parts `["turbo", "seat", "wheels", "wing"]` and prices `[900, 300, 700, 150]`, show the names of parts under `750`, cheapest first, as a list.
    ''', ["Shows `['wing', 'seat', 'wheels']`"],
        'import pandas as pd\ndf = pd.DataFrame({"part": ["turbo", "seat", "wheels", "wing"], "price": [900, 300, 700, 150]})\nprint(df[df["price"] < 750].sort_values("price")["part"].tolist())',
        ['py.pandas-filter', 'py.pandas', 'py.import', 'py.print', 'py.string'],
        [out("Shows `['wing', 'seat', 'wheels']`", "['wing', 'seat', 'wheels']")],
        ['Filter, sort_values, then the column.']),
], [('How do you filter DataFrame rows?', '`df[condition]`, combining with `&` / `|` and brackets.')], PD)

# ---------------------------------------------------------------- 5
lesson(5, 'groupby', 15, ['py.groupby'], [
    teach('Summaries per group', '''
        `groupby` splits rows into groups by a column, then summarises each:

        ```python
        df.groupby("driver")["secs"].min()
        ```

        *"For each driver, the minimum secs"*: everyone's best lap in one line. Other summaries: `mean`, `max`, `count`, `sum`.
    '''),
    read('Best lap per driver', [
        line('import pandas as pd', ''),
        line(LAPS_DF, ''),
        line('best = df.groupby("driver")["secs"].min()', 'A Series indexed by driver.'),
        line('print(best.to_dict())', '', ('What does this show?', ["`{'Ava': 58, 'Lee': 63, 'Sam': 57}`", "`{'Ava': 60}`"], 0, 'Groups come out sorted by name.')),
    ], output="{'Ava': 58, 'Lee': 63, 'Sam': 57}"),
    teach('Several summaries at once', '''
        `.agg([...])` applies several summaries:

        ```python
        df.groupby("driver")["secs"].agg(["min", "mean", "count"])
        ```

        The result is a DataFrame with one row per group and one column per summary.
    '''),
    read('agg', [
        line('import pandas as pd', ''),
        line(LAPS_DF, ''),
        line('stats = df.groupby("driver")["secs"].agg(["min", "count"])', ''),
        line('print(int(stats.loc["Ava", "count"]))', '`.loc[row, col]` reads one cell.', ('What does this show?', ['`2`', '`58`'], 0, '')),
    ], output='2'),
    quiz(
        ('What does `df.groupby("team")["pts"].sum()` give?', ['The total points', 'Total points per team'], 1, ''),
        ('How do you compute several summaries per group?', ['`.agg([...])`', 'Several groupby calls only'], 0, ''),
    ),
    typealong('Team standings', '''
        We'll total points per team and rank them:

        ```
        {'MMS': 43, 'Rival': 30}
        MMS
        ```
    ''', ['py.groupby', 'py.pandas-filter', 'py.pandas', 'py.import', 'py.print', 'py.string'], [
        bwalk('Build `df` with team `["MMS", "Rival", "MMS", "Rival"]` and pts `[25, 18, 18, 12]`', '', '',
              'import pandas as pd\ndf = pd.DataFrame({"team": ["MMS", "Rival", "MMS", "Rival"], "pts": [25, 18, 18, 12]})', '', [probe('df', 'df.shape', '(4, 2)', 'Build the DataFrame.')]),
        bwalk('Store points per team in `totals` and show it as a dict', '', '', 'totals = df.groupby("team")["pts"].sum()\nprint(totals.to_dict())', '', [out('totals', "{'MMS': 43, 'Rival': 30}")]),
        bwalk('Show the leading team', '`.idxmax()` gives the label of the biggest value.', '', 'print(totals.idxmax())', '', [out('leader', "{'MMS': 43, 'Rival': 30}\nMMS")]),
    ]),
    assignment('Spend per category', '''
        Import pandas. With category `["engine", "body", "engine", "wheels"]` and cost `[900, 300, 450, 700]`, show the total cost per category as a dict, then the category with the highest total.
    ''', ["Shows `{'body': 300, 'engine': 1350, 'wheels': 700}` then `engine`"],
        'import pandas as pd\ndf = pd.DataFrame({"category": ["engine", "body", "engine", "wheels"], "cost": [900, 300, 450, 700]})\ntotals = df.groupby("category")["cost"].sum()\nprint(totals.to_dict())\nprint(totals.idxmax())',
        ['py.groupby', 'py.pandas', 'py.import', 'py.print', 'py.string'],
        [out("Shows `{'body': 300, 'engine': 1350, 'wheels': 700}` then `engine`", "{'body': 300, 'engine': 1350, 'wheels': 700}\nengine")],
        ['groupby, sum, to_dict, idxmax.']),
], [('What does groupby do?', 'Splits rows into groups and summarises each.')], PD)

# ---------------------------------------------------------------- 6
lesson(6, 'Cleaning data', 15, ['py.clean'], [
    teach('Real data is messy', '''
        Real data has gaps, typos and wrong types. pandas marks missing values as **NaN** ("not a number").

        - `df.isna().sum()`: count missing per column.
        - `df.dropna()`: drop rows with any missing value.
        - `df["col"].fillna(0)`: fill gaps with a value.
    '''),
    read('Finding and filling gaps', [
        line('import pandas as pd', ''),
        line('df = pd.DataFrame({"driver": ["Ava", "Sam", None], "secs": [58, None, 61]})', '`None` becomes missing.'),
        line('print(int(df["secs"].isna().sum()))', ''),
        line('print(len(df.dropna()))', 'Rows with no gaps.', ('What does this show?', ['`1`', '`3`'], 0, 'Only Ava\'s row is complete.')),
    ], output='1\n1'),
    teach('Fixing types and text', '''
        Numbers often arrive as text like `"58s"`. Fix them with string methods and conversion:

        ```python
        df["secs"] = df["secs"].str.replace("s", "").astype(int)
        ```

        `.str` gives string methods on a whole column: `.strip()`, `.lower()`, `.replace()`. `pd.to_numeric(col, errors="coerce")` turns bad values into NaN instead of crashing.
    '''),
    read('Text to numbers', [
        line('import pandas as pd', ''),
        line('raw = pd.Series([" 58s", "61s ", "oops"])', ''),
        line('clean = pd.to_numeric(raw.str.strip().str.replace("s", ""), errors="coerce")', '"oops" becomes NaN.'),
        line('print(clean.dropna().astype(int).tolist())', '', ('What does this show?', ['`[58, 61]`', 'An error'], 0, '')),
    ], output='[58, 61]'),
    quiz(
        ('What is NaN in pandas?', ['A text value', 'A missing value'], 1, ''),
        ('What does `errors="coerce"` do in `to_numeric`?', ['Crashes on bad values', 'Turns bad values into NaN'], 1, ''),
    ),
    typealong('Clean a lap export', '''
        We'll clean messy exported lap times and average the good ones:

        ```
        [58, 61, 57]
        58.67
        ```
    ''', ['py.clean', 'py.pandas', 'py.import', 'py.print', 'py.string'], [
        bwalk('Import pandas; store `pd.Series(["58s", " 61s", "DNF", "57s ", None])` in `raw`', '', '',
              'import pandas as pd\nraw = pd.Series(["58s", " 61s", "DNF", "57s ", None])', '', [probe('raw', 'len(raw)', '5', 'Create the Series.')]),
        bwalk('Strip, remove `"s"`, convert with `to_numeric(..., errors="coerce")`, drop missing, make ints: store in `secs` and show as a list', '', '',
              'secs = pd.to_numeric(raw.str.strip().str.replace("s", ""), errors="coerce").dropna().astype(int)\nprint(secs.tolist())', '',
              [out('clean', '[58, 61, 57]')]),
        bwalk('Show the mean rounded to 2 decimals', '', '', 'print(round(float(secs.mean()), 2))', '', [out('mean', '[58, 61, 57]\n58.67')]),
    ]),
    assignment('Clean prices', '''
        Import pandas. Clean `pd.Series(["$900", " $300", "n/a", "$150 "])`: strip, remove `"$"`, convert with `errors="coerce"`, drop missing, make ints. Show the list, then the sum.
    ''', ['Shows `[900, 300, 150]` then `1350`'],
        'import pandas as pd\nraw = pd.Series(["$900", " $300", "n/a", "$150 "])\nprices = pd.to_numeric(raw.str.strip().str.replace("$", ""), errors="coerce").dropna().astype(int)\nprint(prices.tolist())\nprint(int(prices.sum()))',
        ['py.clean', 'py.pandas', 'py.import', 'py.print', 'py.string'],
        [out('Shows `[900, 300, 150]` then `1350`', '[900, 300, 150]\n1350')],
        ['Same chain as the lap export.']),
], [('How do you find missing values?', '`df.isna().sum()`')], PD)

# ---------------------------------------------------------------- 7
lesson(7, 'A validated pipeline', 18, ['py.pipeline'], [
    teach('Extract, transform, load', '''
        A data **pipeline** has three stages, often called **ETL**:

        1. **Extract**: read raw data (CSV, API, database).
        2. **Transform**: clean, validate, compute.
        3. **Load**: write the result somewhere useful.

        Write each stage as a function. Then each can be tested alone, and a bad input is caught at the stage where it appears.
    '''),
    read('Three small functions', [
        line('import pandas as pd, io', '`io.StringIO` lets text act like a file.'),
        line('def extract(text):', ''),
        line('    return pd.read_csv(io.StringIO(text))', ''),
        line('def transform(df):', ''),
        line('    return df[df["secs"] > 0]', 'Drop impossible laps.'),
        line('def load(df):', ''),
        line('    return df.to_dict("records")', 'One dict per row.'),
        line('print(load(transform(extract("driver,secs\\nAva,58\\nSam,-1\\n"))))', '', ('What does this show?', ["`[{'driver': 'Ava', 'secs': 58}]`", 'Both rows'], 0, '')),
    ], output="[{'driver': 'Ava', 'secs': 58}]"),
    teach('Validate early, loudly', '''
        Before transforming, check the data has the shape you expect, and **raise** if not:

        ```python
        missing = {"driver", "secs"} - set(df.columns)
        if missing:
            raise ValueError(f"missing columns: {missing}")
        ```

        A pipeline that silently produces wrong numbers is worse than one that stops with a clear error.
    '''),
    read('A schema check', [
        line('import pandas as pd', ''),
        line('def validate(df):', ''),
        line('    missing = {"driver", "secs"} - set(df.columns)', 'Set difference: what is required but absent.'),
        line('    if missing:', 'An empty set counts as False.'),
        line('        raise ValueError(f"missing columns: {sorted(missing)}")', ''),
        line('    return df', ''),
        line('try:', ''),
        line('    validate(pd.DataFrame({"driver": ["Ava"]}))', ''),
        line('except ValueError as e:', ''),
        line('    print(e)', '', ('What does this show?', ["`missing columns: ['secs']`", 'Nothing'], 0, '')),
    ], output="missing columns: ['secs']"),
    quiz(
        ('What does ETL stand for?', ['Edit, Test, Launch', 'Extract, Transform, Load'], 1, ''),
        ('Why validate before transforming?', ['Speed', 'To fail clearly instead of producing wrong results'], 1, ''),
    ),
    typealong('Lap pipeline', '''
        We'll build an extract → validate → transform → load pipeline that writes each driver's best lap to a CSV:

        ```
        driver,best
        Ava,58
        Sam,57
        ```
    ''', ['py.pipeline', 'py.groupby', 'py.clean', 'py.pandas', 'py.raise', 'py.import', 'py.def', 'py.return', 'py.if', 'py.print', 'py.string'], [
        bwalk('Import `pandas as pd, io`; define `extract(text)` returning `pd.read_csv(io.StringIO(text))`', '', '',
              'import pandas as pd, io\ndef extract(text):\n    return pd.read_csv(io.StringIO(text))', '', [probe('extract', 'extract("a,b\\n1,2\\n").shape', '(1, 2)', 'Define `extract`.')]),
        bwalk('Define `validate(df)` raising `ValueError` if `driver` or `secs` is missing, else returning `df`', '', '',
              'def validate(df):\n    missing = {"driver", "secs"} - set(df.columns)\n    if missing:\n        raise ValueError(f"missing columns: {sorted(missing)}")\n    return df', '',
              [pattern('validate', r'def\s+validate\(\s*df\s*\)[\s\S]*raise\s+ValueError', 'Raise when columns are missing.')]),
        bwalk('Define `transform(df)`: drop rows where `secs` isn\'t a positive number, then return best lap per driver as a DataFrame with columns `driver`, `best`', '', '',
              'def transform(df):\n    df["secs"] = pd.to_numeric(df["secs"], errors="coerce")\n    df = df[df["secs"] > 0]\n    return df.groupby("driver")["secs"].min().astype(int).reset_index(name="best")', '`reset_index(name=...)` turns the grouped Series back into a two-column table.',
              [probe('transform', 'transform(pd.DataFrame({"driver": ["a", "a"], "secs": ["5", "x"]})).to_dict("records")', "[{'driver': 'a', 'best': 5}]", 'Define `transform` as described.')]),
        bwalk('Run the pipeline on `"driver,secs\\nAva,58\\nSam,57\\nAva,61\\nSam,oops\\n"`, save to `best.csv` (no index), and show the file\'s text', '', '',
              'out = transform(validate(extract("driver,secs\\nAva,58\\nSam,57\\nAva,61\\nSam,oops\\n")))\nout.to_csv("best.csv", index=False)\nprint(open("best.csv").read().strip())', '',
              [out('csv', 'driver,best\nAva,58\nSam,57')]),
    ]),
    assignment('Spend pipeline', '''
        Build `extract(text)`, `validate(df)` (require columns `item` and `cost`) and `transform(df)` (coerce `cost` to numbers, drop non-positive/missing, return total cost per item as a DataFrame with columns `item`, `total`). Run it on `"item,cost\\noil,24\\noil,30\\ntires,400\\ntires,bad\\n"` and show `out.to_dict("records")`.
    ''', ["Shows `[{'item': 'oil', 'total': 54}, {'item': 'tires', 'total': 400}]`", 'Validates columns'],
        'import pandas as pd, io\ndef extract(text):\n    return pd.read_csv(io.StringIO(text))\ndef validate(df):\n    missing = {"item", "cost"} - set(df.columns)\n    if missing:\n        raise ValueError(f"missing columns: {sorted(missing)}")\n    return df\ndef transform(df):\n    df["cost"] = pd.to_numeric(df["cost"], errors="coerce")\n    df = df[df["cost"] > 0]\n    return df.groupby("item")["cost"].sum().astype(int).reset_index(name="total")\nout = transform(validate(extract("item,cost\\noil,24\\noil,30\\ntires,400\\ntires,bad\\n")))\nprint(out.to_dict("records"))',
        ['py.pipeline', 'py.groupby', 'py.clean', 'py.pandas', 'py.raise', 'py.import', 'py.def', 'py.return', 'py.if', 'py.print', 'py.string'],
        [out("Shows `[{'item': 'oil', 'total': 54}, {'item': 'tires', 'total': 400}]`", "[{'item': 'oil', 'total': 54}, {'item': 'tires', 'total': 400}]"),
         pattern('Validates columns', r'raise\s+ValueError', 'Raise ValueError for missing columns.')],
        ['Same structure as the lap pipeline, with sum instead of min.']),
], [('Why split a pipeline into functions?', 'Each stage can be tested alone and fails clearly where the problem is.')], PD)
