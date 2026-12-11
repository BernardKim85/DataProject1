# DataProject1

Purpose: My pipeline reads penguin measurements, drops unnecessary grouping columns, removes rows with missing values, converts body mass measurements from grams to kilograms, and then provides the number of penguins of each species and the mean values for the numeric columns.

Data source: Palmer Penguins CSV at https://raw.githubusercontent.com/allisonhorst/palmerpenguins/main/inst/extdata/penguins.csv

Commands to run docker image
(From the top of the repo):
```bash
mkdir -p output
docker build -t penguins .
docker run --rm -v "$(pwd)/output:/app/output" penguins
```

Commands to run all five tests with sample data:
(From the top of the repo)
```bash
uv run pytest -v
```

Required configuration: No environment variables are needed, however you must have Docker running to run the pipeline as well as uv in order to run the tests.

Output location: output/penguins.csv

Run Metrics:
Records read: 344
Records rejected: 11
Records written: 3
Elapsed time: 0.25 seconds

Diagram: ![Diagram](assets/my_pipeline_diagram.png)

Data Credits: Palmer Penguins dataset by Allison Horst, Alison Hill, and Kristen Gorman collected at Palmer Station, Antarctica LTER

Horst AM, Hill AP, Gorman KB (2020). palmerpenguins: Palmer
Archipelago (Antarctica) penguin data. R package version 0.1.0.
https://allisonhorst.github.io/palmerpenguins/. doi:
10.5281/zenodo.3960218.

Data license: CC0

Code Credits: pandas, uv, pytest, python, Docker, time