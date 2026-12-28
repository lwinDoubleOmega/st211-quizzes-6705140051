# Markers and strict checking

I registered `smoke`, `slow` and `regression` in the [root pytest configuration](../../pytest.ini). A smoke test checks that a new cart works. The regression test adds two pens and expects both prices in the total.

Run `python3 -m pytest -v` in this folder. The strict-marker test launches a separate collection of `bad_marker_example.py` and checks that pytest rejects the unknown marker. To see that error directly, run `python3 -m pytest --collect-only bad_marker_example.py`.
