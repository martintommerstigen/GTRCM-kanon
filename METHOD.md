# GTRCM research method

This repository is not a finished theory statement. It is a corrigible research record.

The primary methodological rule is:

> **Do not promote a useful representation into ontology merely because it works.**

## Claim statuses

Use these labels explicitly in notes, experiments and derivations.

### REP — representation

A structure introduced to describe, calculate or visualize a regime.

Examples:

- a scalar field used to represent local relational activity;
- a graph used to represent generated continuations;
- coordinates, clocks or metric quantities introduced at a regime level.

A REP can be extremely useful without being fundamental.

### DER — conditional derivation

A result that follows mathematically from explicit assumptions / a stated representation.

A DER must say what it depends on.

Example:

```text
local balance + linear local transport + stationarity
    -> graph Poisson equation
```

This does not make any of the assumptions fundamental.

### GEN — generative claim

A stronger claim that one structure is generated from a prior one without being inserted as an independent assumption.

GEN claims carry the highest burden in this repository.

A pretty arrow is not a GEN result.

### NEG — negative result

A counterexample, failed derivation, non-universality result or demotion of a tempting claim.

Negative results belong in `NEGATIVE_RESULTS.md` and should be linked from the experiment that generated them.

A NEG result narrows the theory's generable continuation space and is therefore positive scientific progress.

## Ontology / regime / projection discipline

Do not pull successful physical nouns downward into the ontological minimum.

Use the research order:

```text
relationing
    -> generated regime / closure / operational distinctions
    -> regime-valid representation
    -> human or other observer-accessible physics
    -> candidate cross-regime invariants
```

Terms such as

```text
space, time, mass, particle, field, energy, matter
```

are not automatically primitive because they occur in successful human physics.

For each physical structure, ask:

1. **ACCESS** — what differences could the relevant regime make operative?
2. **PROJECTION** — what representation stabilized those differences?
3. **RESISTANCE** — where did independent structure / experiment prevent arbitrary projection?
4. **INVARIANT** — what survived relevant transformations or independent access routes?

## Provenance

Historical GTRCM material is evidence of the theory's development, not an authority over later work.

When an older claim is corrected:

- preserve the old claim's provenance;
- state the correction explicitly;
- do not silently rewrite history;
- do not let an old name force ontological continuity.

A term may survive while the structure it refers to changes. Treat persistent terminology as a Theseus-style operational identity, not proof of invariant ontology.

## Experiments

Every experiment should separate:

```text
GENERATED
ASSUMED
MEASURED
DERIVED
NOT DERIVED
FALSIFIERS
```

Prefer measurements that are independent of the quantity whose equality is being tested.

Bad pattern:

```text
define A = X
define B = X
observe A = B
```

Better pattern:

```text
generate system S
measure A(S) by protocol P_A
measure B(S) by independent protocol P_B
vary S
ask whether A/B becomes universal
```

## Universality claims

A stable numerical coincidence under one parameter set is not universality.

When proposing a universal relation:

- vary size;
- vary shape;
- vary internal state;
- vary composition / local rule where admissible;
- vary coarse-graining scale;
- search for counterexample pairs;
- preserve failed parameter regions.

The current mass/gravity work is an example: the first toy made equivalence possible by a shared definition; the next test separated the measurements and found that integrated relational density does not automatically equal canonical translational inertia.

## Mathematics boundary

Mathematics can derive consequences from represented distinctions. It cannot non-trivially represent a pre-differentiated `atomos` without introducing distinctions in the representation.

Therefore always ask of a mathematical object:

> Which distinction has already been introduced in order for this object to exist in the model?

## Language discipline

Prefer verbs / operations where nouns would prematurely reify.

In particular:

- relationing is primitive in the research program;
- relata may be generated / stabilized by relationing;
- `atomos` means irreducible to non-relationing parts, not spatially smallest;
- local / superlocal descriptions are preferred over an assumed global state;
- `not-NEI` is not automatically `JA`.

## Repository rule

`CORE.md` should remain empty until a claim survives enough independent pressure to deserve promotion.

The repository should make it easier to reconstruct **why** a claim is present, not merely state the latest polished version.
