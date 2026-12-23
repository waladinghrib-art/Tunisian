Check out the final product: https://tunisian-conjugator.onrender.com/

Stress is still not definitive

## Tests

    pip install pytest
    python -m pytest tests

`tests/snapshot.json` holds the expected forms for the verbs in `tests/cases.py`.
After deliberately changing a rule, check the new forms are right, then run
`python tests/update_snapshot.py` and commit the updated snapshot.
