# Relative Technological Advantage Index (RTAI)

RTAI is a research specification for comparing compute systems and testing whether changes in their relative technical advantage improve forecasts of supplier pricing power. Nvidia is the planned first case study. The vocabulary is supplier-neutral.

## Specification

- [Ontology and measurement specification](ontology/rtai.ttl)
- [Research hypotheses and falsification criteria](ontology/hypotheses.ttl)
- [Executable SHACL constraints](shapes/rtai.shacl.ttl)
- [Conformance cases](tests/cases.ttl) and [synthetic snapshot](fixtures/snapshot.ttl)

The draft validates one numeric component per comparison and records the exact operands of its logarithm. Each comparison is relative to the eligible alternatives in its supplied evidence snapshot. Coverage gaps describe the snapshot. Cross-snapshot identity and retention require a versioned evidence store. The scope of this draft is the model and conformance suite. Data collection, scoring software, composite weighting, and empirical predictive validation are future milestones.

## Run conformance

With Python 3.12 and [uv](https://docs.astral.sh/uv/), run from the repository root.

```sh
uv run --python 3.12 --no-project --with-requirements requirements.txt python -m unittest discover -s tests -v
```

The suite loads the Turtle graphs with RDFLib and validates the fixtures with pySHACL. A valid fixture must conform. A rejected fixture must produce the specified shape or SPARQL constraint violation. The suite includes a historical replay fixture with a later correction and a separate fixture for replay after that correction is published.

## License and data

Code, ontology, shapes, tests, and documentation are under [Apache-2.0](LICENSE). The illustrative data in [fixtures](fixtures/) is original synthetic material dedicated under [CC0 1.0](https://creativecommons.org/publicdomain/zero/1.0/).

Third-party evidence retains its source terms. Redistribute source data only where permission is established and record the applicable license, attribution, and provenance. A source link or public accessibility alone grants no redistribution rights. Keep private trading data, brokerage access, and proprietary material outside the project.
