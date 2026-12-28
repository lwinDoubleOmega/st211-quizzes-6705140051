# Lab 05 – Parameterization

I used `pytest.mark.parametrize` to run one test with multiple inputs. The [basic tests](basic-parameterization/) check even and odd numbers and factorials. The [multiple parameter tests](multiple-parameters/) check discounts and invalid percentages.

Stacking three values for x with two values for y runs six combinations. Each row in a single list of tuples gives just one case.

## Identifying the failed case

In [parameter IDs](parameter-ids/) I compared the default names for dictionaries with an explicit `ids=` list. I also used `pytest.param` to give individual discounts names and mark one deliberately incorrect square as an expected failure. For that case, 5 squared is 25 and the example expects 20.

[Parameterized fixtures](parametrized-fixtures/) use browser and database names to demonstrate setup and teardown. [Data-driven tests](data-driven-testing/) load the cases from separate CSV and JSON files.

Run from this folder.

```bash
python3 -m pytest -v -ra
python3 -m pytest multiple-parameters/test_multi.py -s
python3 -m pytest parameter-ids --collect-only -q
python3 -m pytest parametrized-fixtures -s
```
