# Slice 3's failed tests left out, for classification, 2026-11-27

As the user asked on 2026-11-27: for each of the 70 failed tests that Slice 3's
replay left out of a selection, in 15 records, what a person needs to classify
it as one of D-021's causes, F, C, N or O, as D-022 applies them. D-031 has the
user classify them after the Next bet's outcome, as D-021 to D-023 did for the
window's 14.

Everything below is FACT, read from the copies of the records in this folder,
`2026-11-27-slice-3-records-<project>.jsonl`; the pilots' CSVs,
`pilot-search/<project>-red-runs.csv`; the pilots' configurations in `pilots/`;
the clones, `~/code/distiller-pilots/<project>`; and each pull request's folder
in the work directory, `~/code/distiller-replay/slice-3/<project>/<pr>/`, where
`junit.xml` is the full run at H, `rerun.xml` the rerun of its failed tests at
H, and `junit-m.xml` the run at M that recorded the coverage. Nothing was run
for this note, and the agent gives no cause and no inference about one: the
classification is the user's (Non-goals). Quotes keep printable ASCII and are
cut. Each test's row at M, with its run's paths with no column and import-only
ones, is in `2026-11-27-slice-3-report.txt`.

## What the 15 runs have in common

- M is the merge-base: in each record, `coverage_commit` is `merge_base`.
- Each pilot's coverage measures its own package alone, the `coverage_source`
  of its configuration: `zhaquirks`, `pydantic`, `mitmproxy` and
  `electricitymap`. A path outside it has no column, and so has a file that M
  does not hold.
- In 11 of the 15 runs no changed path has a column, so no test's row can hold
  one. In the other 4, zha-device-handlers #5200, pydantic #12294 and #12873,
  and electricitymaps-contrib #8515, no test left out holds a changed path in
  its row.
- No pull request changed the file of a test that it left out.
- 10 of pydantic's 11 runs change files under `pydantic-core/`: its Rust code,
  under `pydantic-core/src/`, which the pilot's build compiles into the
  extension module `pydantic_core._pydantic_core`, its Python package, under
  `pydantic-core/python/`, or its tests. None of those paths has a column.
- pydantic's #13345 and #13346 have one head, e75500892f78, and one M,
  5d4a3c8cb356, so their records leave out the same 6 tests; by D-021 each
  record's tests count, 12 in all.
- The 70 hold 59 distinct node ids, 9 of them in more than one record.
- Each of the 70 failed in the full run and again in the rerun. Each passed at
  M but the 2 of electricitymaps-contrib #8515, which failed at M too.

## The runs

| Pilot | PR | Run, start | CI job, in the CSV | H | M | Commits | Verdict | Changed paths, with a column | Left out |
|---|---|---|---|---|---|---|---|---|---|
| zha-device-handlers | #4801 | 22543324927, 2026-03-01T12:22:27Z | failed, steps no longer given | 96c2ece16b93 | becb06881a8a | 2 | missed | 1, 0 | 1 |
| zha-device-handlers | #5200 | 30426367609, 2026-07-29T05:52:37Z | failed in a test step, Run pytest | 8e5e7951096e | b139f815ce3e | 1 | missed | 1, 1 | 2 |
| pydantic | #12294 | 27846495863, 2026-06-19T20:15:18Z | failed in a test step, Run pytest | cd4e21cb72cc | 8dbb2a104f6c | 7 | caught | 49, 1 | 10 |
| pydantic | #12731 | 21199162244, 2026-01-21T06:05:52Z | failed, steps no longer given | e8a47ff1b429 | 2fdcf1c4ec24 | 1 | missed | 2, 0 | 21 |
| pydantic | #12831 | 22212866771, 2026-02-20T05:41:03Z | failed, steps no longer given | 339bee3b1fc7 | e2470302654d | 1 | missed | 4, 0 | 2 |
| pydantic | #12840 | 22252756085, 2026-02-21T07:25:43Z | failed, steps no longer given | 89317f810bbb | 12288b15e6f6 | 2 | missed | 2, 0 | 1 |
| pydantic | #12873 | 22532846438, 2026-03-01T01:03:44Z | failed, steps no longer given | cc66fd9dde22 | 95dc3ee5b191 | 3 | caught | 8, 1 | 13 |
| pydantic | #12944 | 23479201192, 2026-03-24T08:04:10Z | failed, steps no longer given | ae368a88fc2e | 0574aaab3f38 | 1 | missed | 4, 0 | 1 |
| pydantic | #13344 | 28203356016, 2026-06-25T22:03:22Z | failed in a test step, Run pytest | 7eb2b47bfc90 | 5d4a3c8cb356 | 1 | missed | 5, 0 | 2 |
| pydantic | #13345 | 28205637890, 2026-06-25T22:55:10Z | failed in a test step, Run pytest | e75500892f78 | 5d4a3c8cb356 | 1 | caught | 10, 0 | 6 |
| pydantic | #13346 | 28205802564, 2026-06-25T22:59:17Z | failed in a test step, Run pytest | e75500892f78 | 5d4a3c8cb356 | 1 | caught | 10, 0 | 6 |
| pydantic | #13502 | 30155047750, 2026-07-25T10:45:53Z | failed, steps no longer given | 76a864be17c1 | a2a6577d4c32 | 1 | missed | 3, 0 | 1 |
| pydantic | #13506 | 30216803342, 2026-07-26T19:25:05Z | failed in a test step, Run pytest | 08e699549e98 | a2a6577d4c32 | 1 | missed | 2, 0 | 1 |
| mitmproxy | #8424 | 34000151028, 2026-09-06T00:00:38Z | failed in a test step, Run tox -e py3.12 | f9210c5c867d | 2ac5b089d953 | 3 | missed | 3, 0 | 1 |
| electricitymaps-contrib | #8515 | 27272163882, 2026-06-10T11:11:08Z | failed in a test step, Run tests | 0cbc973a4854 | 19804e15f27b | 10 | caught | 195, 9 | 2 |

## zha-device-handlers

### #4801, missed

From the merge-base to H, 2 commits: "Apply pre-commit auto fixes"; "Add quirk for Tuya TS0726 multi-gang switch (Beseed/Moes)". The changed paths:

| Path | Change | Column |
|---|---|---|
| `zhaquirks/tuya/ts0726.py` | +206 -0 | none |

| Node id | Code at H | Full run at H | Rerun | At M |
|---|---|---|---|---|
| `tests/test_tuya_spells.py::test_tuya_spell` | `tests/test_tuya_spells.py:79` | failure: AssertionError: assert 2 == 1 + where 2 = <AsyncMock id='140018861397232'>.call_count | failure, the same | passed |

`tests/test_tuya_spells.py` builds `ENCHANTED_QUIRKS` when it is imported: every
quirk in zigpy's `DEVICE_REGISTRY.registry_v1` that is an `EnchantedDevice`,
so every such quirk that `zhaquirks` registers when imported,
`zhaquirks/tuya/ts0726.py`'s among them at #4801's head. `test_tuya_spell`
configures each such device with `zigpy.zcl.Cluster.request` mocked, and asserts
that the mock was called as many times as the device has spells enabled.
#4801's only change adds `zhaquirks/tuya/ts0726.py`, which M does not hold, and
the test's row at M is `zhaquirks/__init__.py` and `zhaquirks/tuya/__init__.py`.

### #5200, missed

From the merge-base to H, 1 commit: "Add network LED switch for Sonoff S60ZBTPF smart plug". The changed paths:

| Path | Change | Column |
|---|---|---|
| `zhaquirks/sonoff/s60zbtpf.py` | +28 -0 | yes |

| Node id | Code at H | Full run at H | Rerun | At M |
|---|---|---|---|---|
| `tests/test_sonoff_s60zbtpf.py::test_sonoff_plug_quirk_selection[8195-False]` | `tests/test_sonoff_s60zbtpf.py:43` | failure: assert True is False + where True = isinstance(<zhaquirks.sonoff.s60zbtpf.SonoffS60OnOff object at 0x717577e25b20>, SonoffS60OnOff) | failure, the same | passed |
| `tests/test_sonoff_s60zbtpf.py::test_sonoff_plug_quirk_selection[8196-False]` | `tests/test_sonoff_s60zbtpf.py:43` | failure: assert True is False + where True = isinstance(<zhaquirks.sonoff.s60zbtpf.SonoffS60OnOff object at 0x717577e274d0>, SonoffS60OnOff) | failure, the same | passed |

`test_sonoff_plug_quirk_selection` builds a device with
`zigpy_device_from_v2_quirk("SONOFF", "S60ZBTPF", ...)` for each firmware version
of its parameters, and asserts whether its clusters are `SonoffS60OnOff` and
`SonoffS60ElectricalMeasurement`; the two left out are the firmware versions
8195 and 8196, `S60_POWER_FIX_FW_VERSION` and one above it, for which it expects
neither. #5200's only change, `zhaquirks/sonoff/s60zbtpf.py`, has a column, and
both tests' row at M is `zhaquirks/device.py` alone.

## pydantic

`tests/test_docs.py` parametrizes `test_docs_examples` with
`find_examples(str(DOCS_ROOT))`, the code examples of the markdown files under
`docs/`, and `test_docstrings_examples` with `find_examples(str(SOURCES_ROOT))`,
those of the docstrings under `pydantic/`, so each node id names the file and
the lines of its example; each test runs its example and fails when what the
example prints differs from what the file writes, `Print output changed`. No
pull request below changes a file that such a node id names.

`test_public_internal`, in `tests/test_exports.py`, globs `pydantic/*.py` and
`pydantic/experimental/*.py`, and executes each module that is not imported
yet, through `importlib.util.spec_from_file_location` and
`spec.loader.exec_module`, giving up on a module only at an `ImportError`.

### #12294, caught

From the merge-base to H, 7 commits: "Merge remote-tracking branch 'origin/main' into dh/core-inline-definitions"; "import definition inlining patch from 'pydantic-core'"; "Merge branch 'main' into dh/core-inline-definitions", and 4 more. The changed paths:

49 paths, 1 of them with a column: `pydantic/_internal/_generate_schema.py`. Those with no column, by folder, the largest: `pydantic-core/src/validators/` 46, `pydantic-core/src/validators/shared/` 1, `pydantic-core/tests/validators/` 1.

| Node id | Code at H | Full run at H | Rerun | At M |
|---|---|---|---|---|
| `tests/benchmarks/test_model_eq.py::test_model_eq_extra_forbid` | `tests/benchmarks/test_model_eq.py:20` | failure: AttributeError: __init__ | failure, the same | passed |
| `tests/test_deprecated.py::test_construct` | `tests/test_deprecated.py:714` | failure: Failed: DID NOT WARN. No warnings of type (<class 'pydantic.warnings.PydanticDeprecatedSince20'>,) were emitted. Emitted warnings: []. | failure, the same | passed |
| `tests/test_deprecated.py::test_copy_and_set_values` | `tests/test_deprecated.py:750` | failure: AttributeError: __init__ | failure, the same | passed |
| `tests/test_deprecated.py::test_dict` | `tests/test_deprecated.py:668` | failure: AttributeError: __init__ | failure, the same | passed |
| `tests/test_deprecated.py::test_get_value` | `tests/test_deprecated.py:760` | failure: AttributeError: __init__ | failure, the same | passed |
| `tests/test_deprecated.py::test_json` | `tests/test_deprecated.py:674` | failure: AttributeError: __init__ | failure, the same | passed |
| `tests/test_deprecated.py::test_json_schema` | `tests/test_deprecated.py:723` | failure: AttributeError: __init__ | failure, the same | passed |
| `tests/test_deprecated.py::test_parse_file` | `tests/test_deprecated.py:699` | failure: Failed: DID NOT WARN. No warnings of type (<class 'pydantic.warnings.PydanticDeprecatedSince20'>,) were emitted. Emitted warnings: []. | failure, the same | passed |
| `tests/test_deprecated.py::test_parse_obj` | `tests/test_deprecated.py:690` | failure: Failed: DID NOT WARN. No warnings of type (<class 'pydantic.warnings.PydanticDeprecatedSince20'>,) were emitted. Emitted warnings: []. | failure, the same | passed |
| `tests/test_deprecated.py::test_validate` | `tests/test_deprecated.py:736` | failure: Failed: DID NOT WARN. No warnings of type (<class 'pydantic.warnings.PydanticDeprecatedSince20'>,) were emitted. Emitted warnings: []. | failure, the same | passed |

### #12731, missed

From the merge-base to H, 1 commit: "fix: use validator name instead of tag in tagged union error location". The changed paths:

| Path | Change | Column |
|---|---|---|
| `pydantic-core/src/validators/union.rs` | +2 -2 | none |
| `pydantic-core/tests/validators/test_tagged_union.py` | +42 -4 | none |

| Node id | Code at H | Full run at H | Rerun | At M |
|---|---|---|---|---|
| `tests/test_discriminated_union.py::test_callable_discriminated_union_recursive` | `tests/test_discriminated_union.py:1667` | failure: AssertionError: assert [{'ctx': {'di...member', ...}] == [{'ctx': {'di...member', ...}] At index 0 diff: {'type': 'invalid_union_member', 'l | failure, the same | passed |
| `tests/test_discriminated_union.py::test_discriminated_annotated_union` | `tests/test_discriminated_union.py:248` | failure: AssertionError: assert [{'input': {'...': 'missing'}] == [{'input': {'...': 'missing'}] At index 0 diff: {'type': 'missing', 'loc': ('pet', | failure, the same | passed |
| `tests/test_discriminated_union.py::test_discriminated_union_validation[discriminator-discriminator]` | `tests/test_discriminated_union.py:144` | failure: AssertionError: assert [{'input': {'...': 'missing'}] == [{'input': {'...': 'missing'}] At index 0 diff: {'type': 'missing', 'loc': ('pet', | failure, the same | passed |
| `tests/test_discriminated_union.py::test_discriminated_union_validation[discriminator-field_discriminator]` | `tests/test_discriminated_union.py:144` | failure: AssertionError: assert [{'input': {'...': 'missing'}] == [{'input': {'...': 'missing'}] At index 0 diff: {'type': 'missing', 'loc': ('pet', | failure, the same | passed |
| `tests/test_discriminated_union.py::test_discriminated_union_validation[discriminator-field_str]` | `tests/test_discriminated_union.py:144` | failure: AssertionError: assert [{'input': {'...': 'missing'}] == [{'input': {'...': 'missing'}] At index 0 diff: {'type': 'missing', 'loc': ('pet', | failure, the same | passed |
| `tests/test_discriminated_union.py::test_discriminated_union_validation[field_discriminator-discriminator]` | `tests/test_discriminated_union.py:144` | failure: AssertionError: assert [{'input': {'...': 'missing'}] == [{'input': {'...': 'missing'}] At index 0 diff: {'type': 'missing', 'loc': ('pet', | failure, the same | passed |
| `tests/test_discriminated_union.py::test_discriminated_union_validation[field_discriminator-field_discriminator]` | `tests/test_discriminated_union.py:144` | failure: AssertionError: assert [{'input': {'...': 'missing'}] == [{'input': {'...': 'missing'}] At index 0 diff: {'type': 'missing', 'loc': ('pet', | failure, the same | passed |
| `tests/test_discriminated_union.py::test_discriminated_union_validation[field_discriminator-field_str]` | `tests/test_discriminated_union.py:144` | failure: AssertionError: assert [{'input': {'...': 'missing'}] == [{'input': {'...': 'missing'}] At index 0 diff: {'type': 'missing', 'loc': ('pet', | failure, the same | passed |
| `tests/test_discriminated_union.py::test_discriminated_union_validation[field_str-discriminator]` | `tests/test_discriminated_union.py:144` | failure: AssertionError: assert [{'input': {'...': 'missing'}] == [{'input': {'...': 'missing'}] At index 0 diff: {'type': 'missing', 'loc': ('pet', | failure, the same | passed |
| `tests/test_discriminated_union.py::test_discriminated_union_validation[field_str-field_discriminator]` | `tests/test_discriminated_union.py:144` | failure: AssertionError: assert [{'input': {'...': 'missing'}] == [{'input': {'...': 'missing'}] At index 0 diff: {'type': 'missing', 'loc': ('pet', | failure, the same | passed |
| `tests/test_discriminated_union.py::test_discriminated_union_validation[field_str-field_str]` | `tests/test_discriminated_union.py:144` | failure: AssertionError: assert [{'input': {'...': 'missing'}] == [{'input': {'...': 'missing'}] At index 0 diff: {'type': 'missing', 'loc': ('pet', | failure, the same | passed |
| `tests/test_discriminated_union.py::test_generic` | `tests/test_discriminated_union.py:502` | failure: AssertionError: Regex pattern did not match. Regex: 'Container\\[str\\]\\nresult\\.Success\\.data' Input: "1 validation error for Container[ | failure, the same | passed |
| `tests/test_discriminated_union.py::test_sequence_discriminated_union_validation` | `tests/test_discriminated_union.py:1397` | failure: AssertionError: assert [{'input': {'...': 'missing'}] == [{'input': {'...': 'missing'}] At index 0 diff: {'type': 'missing', 'loc': ('items' | failure, the same | passed |
| `tests/test_discriminated_union.py::test_sequence_discriminated_union_validation_with_validator` | `tests/test_discriminated_union.py:1437` | failure: AssertionError: assert [{'input': {'...': 'missing'}] == [{'input': {'...': 'missing'}] At index 0 diff: {'type': 'missing', 'loc': ('items' | failure, the same | passed |
| `tests/test_discriminated_union.py::test_union_in_submodel` | `tests/test_discriminated_union.py:1165` | failure: assert [{'ctx': {'ex...odel1'", ...}] == [{'ctx': {'ex...odel1'", ...}] At index 0 diff: {'type': 'literal_error', 'loc': ('submodel', 'SubM | failure, the same | passed |
| `tests/test_docs.py::test_docs_examples[docs/concepts/unions.md:200-237]` | `tests/test_docs.py:190` | failure: Failed: Print output changed code: --- before +++ after @@ -229,208 +229,208 @@ Model(pet={'pet_type': 'dog'}, n=1) except ValidationError a | failure, the same | passed |
| `tests/test_docs.py::test_docs_examples[docs/concepts/unions.md:413-468]` | `tests/test_docs.py:190` | failure: Failed: Print output changed code: --- before +++ after @@ -451,430 +451,430 @@ Model(pet={'pet_type': 'cat', 'color': 'red'}, n='1') except | failure, the same | passed |
| `tests/test_docs.py::test_docs_examples[docs/concepts/unions.md:497-589]` | `tests/test_docs.py:190` | failure: Failed: Print output changed code: --- before +++ after @@ -565,518 +565,518 @@ DiscriminatedModel.model_validate({'x': {'x': {'x': 1}}}) ex | failure, the same | passed |
| `tests/test_docs.py::test_docstrings_examples[pydantic/types.py:3196-3221]` | `tests/test_docs.py:166` | failure: Failed: Print output changed code: --- before +++ after @@ -3213,3204 +3213,3204 @@ Model.model_validate(invalid_json_data) except Validatio | failure, the same | passed |
| `tests/test_types.py::test_json_value` | `tests/test_types.py:6708` | failure: AssertionError: assert [{'input': El...-json-value'}] == [{'input': El...-json-value'}] At index 0 diff: {'type': 'invalid-json-value', 'loc | failure, the same | passed |
| `tests/test_validate_call.py::test_annotated_discriminator` | `tests/test_validate_call.py:801` | failure: AssertionError: assert [{'input': {'...': 'missing'}] == [{'input': {'...': 'missing'}] At index 0 diff: {'type': 'missing', 'loc': (0, 'Dog | failure, the same | passed |

### #12831, missed

From the merge-base to H, 1 commit: "fix: exclude tag from error location for callable discriminators". The changed paths:

| Path | Change | Column |
|---|---|---|
| `pydantic-core/src/validators/union.rs` | +13 -3 | none |
| `pydantic-core/tests/validators/test_tagged_union.py` | +1 -1 | none |
| `tests/test_discriminated_union.py` | +60 -2 | none |
| `tests/test_types.py` | +1 -1 | none |

| Node id | Code at H | Full run at H | Rerun | At M |
|---|---|---|---|---|
| `tests/test_docs.py::test_docs_examples[docs/concepts/unions.md:497-589]` | `tests/test_docs.py:190` | failure: Failed: Print output changed code: --- before +++ after @@ -565,518 +565,518 @@ DiscriminatedModel.model_validate({'x': {'x': {'x': 1}}}) ex | failure, the same | passed |
| `tests/test_docs.py::test_docstrings_examples[pydantic/types.py:3194-3219]` | `tests/test_docs.py:166` | failure: Failed: Print output changed code: --- before +++ after @@ -3211,3202 +3211,3202 @@ Model.model_validate(invalid_json_data) except Validatio | failure, the same | passed |

### #12840, missed

From the merge-base to H, 2 commits: "Fix: Added AliasPath support for nested models in ElegantClass"; "Fix: Added AliasPath support for nested models in ElegantClass". The changed paths:

| Path | Change | Column |
|---|---|---|
| `pydantic/models.py` | +14 -0 | none |
| `pydantic/pydantic.py` | +15 -0 | none |

| Node id | Code at H | Full run at H | Rerun | At M |
|---|---|---|---|---|
| `tests/test_exports.py::test_public_internal` | `tests/test_exports.py:33` | failure: NameError: name 'BaseModel' is not defined | failure, the same | passed |

#12840 adds `pydantic/models.py` and `pydantic/pydantic.py`, which M does not
hold, so neither has a column.

### #12873, caught

From the merge-base to H, 3 commits: "revert self schema"; "fix pydantic core test"; "Support return as is serializer". The changed paths:

| Path | Change | Column |
|---|---|---|
| `pydantic-core/python/pydantic_core/__init__.py` | +2 -0 | none |
| `pydantic-core/python/pydantic_core/core_schema.py` | +21 -0 | none |
| `pydantic-core/src/serializers/shared.rs` | +2 -0 | none |
| `pydantic-core/src/serializers/type_serializers/mod.rs` | +1 -0 | none |
| `pydantic-core/src/serializers/type_serializers/return_as_is.rs` | +60 -0 | none |
| `pydantic-core/tests/serializers/test_return_as_is.py` | +30 -0 | none |
| `pydantic-core/tests/test_schema_functions.py` | +2 -1 | none |
| `pydantic/_internal/_generate_schema.py` | +3 -0 | yes |

| Node id | Code at H | Full run at H | Rerun | At M |
|---|---|---|---|---|
| `tests/test_deprecated.py::test_json_schema` | `tests/test_deprecated.py:723` | failure: TypeError: No method for generating JsonSchema for core_schema.type='return-as-is' (expected: GenerateJsonSchema.return_as_is_schema) | failure, the same | passed |
| `tests/test_json_schema.py::test_chain_schema` | `tests/test_json_schema.py:5968` | failure: TypeError: No method for generating JsonSchema for core_schema.type='return-as-is' (expected: GenerateJsonSchema.return_as_is_schema) | failure, the same | passed |
| `tests/test_json_schema.py::test_deprecated_classes_json_schema[BaseModel]` | `tests/test_json_schema.py:6438` | failure: TypeError: No method for generating JsonSchema for core_schema.type='return-as-is' (expected: GenerateJsonSchema.return_as_is_schema) | failure, the same | passed |
| `tests/test_json_schema.py::test_deprecated_classes_json_schema[pydantic-dataclass]` | `tests/test_json_schema.py:6438` | failure: TypeError: No method for generating JsonSchema for core_schema.type='return-as-is' (expected: GenerateJsonSchema.return_as_is_schema) | failure, the same | passed |
| `tests/test_json_schema.py::test_json_schema_arguments_v3_aliases` | `tests/test_json_schema.py:7024` | failure: TypeError: No method for generating JsonSchema for core_schema.type='return-as-is' (expected: GenerateJsonSchema.return_as_is_schema) | failure, the same | passed |
| `tests/test_json_schema.py::test_json_schema_arguments_v3_var_kwargs_unpacked_typed_dict_not_required` | `tests/test_json_schema.py:6997` | failure: TypeError: No method for generating JsonSchema for core_schema.type='return-as-is' (expected: GenerateJsonSchema.return_as_is_schema) | failure, the same | passed |
| `tests/test_json_schema.py::test_json_schema_arguments_v3_var_kwargs_unpacked_typed_dict_required` | `tests/test_json_schema.py:6968` | failure: TypeError: No method for generating JsonSchema for core_schema.type='return-as-is' (expected: GenerateJsonSchema.return_as_is_schema) | failure, the same | passed |
| `tests/test_json_schema.py::test_schema_no_definitions` | `tests/test_json_schema.py:1720` | failure: TypeError: No method for generating JsonSchema for core_schema.type='return-as-is' (expected: GenerateJsonSchema.return_as_is_schema) | failure, the same | passed |
| `tests/test_json_schema.py::test_union_format_primitive_type_array_deduplicated` | `tests/test_json_schema.py:7199` | failure: TypeError: No method for generating JsonSchema for core_schema.type='return-as-is' (expected: GenerateJsonSchema.return_as_is_schema) | failure, the same | passed |
| `tests/test_type_adapter.py::test_core_schema_respects_defer_build[schema-DataClassModel-config4]` | `tests/test_type_adapter.py:599` | failure: TypeError: No method for generating JsonSchema for core_schema.type='return-as-is' (expected: GenerateJsonSchema.return_as_is_schema) | failure, the same | passed |
| `tests/test_type_adapter.py::test_core_schema_respects_defer_build[schema-DynamicModel-config2]` | `tests/test_type_adapter.py:599` | failure: TypeError: No method for generating JsonSchema for core_schema.type='return-as-is' (expected: GenerateJsonSchema.return_as_is_schema) | failure, the same | passed |
| `tests/test_type_adapter.py::test_core_schema_respects_defer_build[schema-Model-config0]` | `tests/test_type_adapter.py:599` | failure: TypeError: No method for generating JsonSchema for core_schema.type='return-as-is' (expected: GenerateJsonSchema.return_as_is_schema) | failure, the same | passed |
| `tests/test_types_typeddict.py::test_typeddict_core_schema_no_cls_extra_config` | `tests/test_types_typeddict.py:1072` | failure: TypeError: No method for generating JsonSchema for core_schema.type='return-as-is' (expected: GenerateJsonSchema.return_as_is_schema) | failure, the same | passed |

### #12944, missed

From the merge-base to H, 1 commit: "Fix model_dump to include extra fields from __pydantic_extra__". The changed paths:

| Path | Change | Column |
|---|---|---|
| `pydantic-core/src/serializers/fields.rs` | +11 -9 | none |
| `pydantic-core/src/serializers/type_serializers/model.rs` | +12 -1 | none |
| `pydantic-core/tests/serializers/test_model.py` | +96 -4 | none |
| `tests/test_main.py` | +122 -0 | none |

| Node id | Code at H | Full run at H | Rerun | At M |
|---|---|---|---|---|
| `tests/test_serialize.py::test_serialize_extra_allow_subclass_1` | `tests/test_serialize.py:45` | failure: AssertionError: assert {'inner': {'x': 1, 'y': 2}} == {'inner': {'x': 1}} Differing items: {'inner': {'x': 1, 'y': 2}} != {'inner': {'x': 1} | failure, the same | passed |

### #13344, missed

From the merge-base to H, 1 commit: "fix: reset SerCheck level for collection item serializers in union context". The changed paths:

| Path | Change | Column |
|---|---|---|
| `pydantic-core/src/serializers/type_serializers/dict.rs` | +5 -2 | none |
| `pydantic-core/src/serializers/type_serializers/list.rs` | +3 -1 | none |
| `pydantic-core/src/serializers/type_serializers/set_frozenset.rs` | +4 -1 | none |
| `pydantic-core/src/serializers/type_serializers/tuple.rs` | +1 -0 | none |
| `tests/test_type_adapter.py` | +48 -0 | none |

| Node id | Code at H | Full run at H | Rerun | At M |
|---|---|---|---|---|
| `tests/test_serialize.py::test_subclass_support_unions_with_forward_ref` | `tests/test_serialize.py:1210` | failure: AssertionError: assert {'items': [{}, {}]} == {'items': [{'...'bar_id': 3}]} Differing items: {'items': [{}, {}]} != {'items': [{'bar_id': 1 | failure, the same | passed |
| `tests/test_types.py::test_union_compound_types` | `tests/test_types.py:5526` | failure: UserWarning: Pydantic serializer warnings: PydanticSerializationUnexpectedValue(Expected 'str' - serialized value may not be as expected [fi | failure, the same | passed |

### #13345, caught

From the merge-base to H, 1 commit: "fix: prevent inner unions in collections from incorrectly using top-level strict checking". The changed paths:

| Path | Change | Column |
|---|---|---|
| `pydantic-core/src/serializers/extra.rs` | +6 -0 | none |
| `pydantic-core/src/serializers/type_serializers/dataclass.rs` | +1 -0 | none |
| `pydantic-core/src/serializers/type_serializers/dict.rs` | +8 -2 | none |
| `pydantic-core/src/serializers/type_serializers/list.rs` | +5 -1 | none |
| `pydantic-core/src/serializers/type_serializers/model.rs` | +1 -0 | none |
| `pydantic-core/src/serializers/type_serializers/set_frozenset.rs` | +6 -1 | none |
| `pydantic-core/src/serializers/type_serializers/tuple.rs` | +2 -0 | none |
| `pydantic-core/src/serializers/type_serializers/union.rs` | +1 -1 | none |
| `pydantic-core/tests/serializers/test_union.py` | +53 -0 | none |
| `tests/test_type_adapter.py` | +48 -0 | none |

| Node id | Code at H | Full run at H | Rerun | At M |
|---|---|---|---|---|
| `tests/benchmarks/test_model_serialization.py::test_complex_model_serialization` | `tests/benchmarks/test_model_serialization.py:23` | failure: UserWarning: Pydantic serializer warnings: PydanticSerializationUnexpectedValue(Expected 'int' - serialized value may not be as expected [fi | failure, the same | passed |
| `tests/benchmarks/test_model_serialization.py::test_model_json_serialization` | `tests/benchmarks/test_model_serialization.py:38` | failure: UserWarning: Pydantic serializer warnings: PydanticSerializationUnexpectedValue(Expected 'int' - serialized value may not be as expected [fi | failure, the same | passed |
| `tests/test_root_model.py::test_root_model_dump_with_base_model[BR]` | `tests/test_root_model.py:468` | failure: AssertionError: assert [{}, {}, {'value': 'abc'}] == [1, 2, {'value': 'abc'}] At index 0 diff: {} != 1 Use -v to get more diff | failure, the same | passed |
| `tests/test_root_model.py::test_root_model_dump_with_base_model[RB]` | `tests/test_root_model.py:468` | failure: UserWarning: Pydantic serializer warnings: PydanticSerializationUnexpectedValue(Expected 'RModel' - serialized value may not be as expected | failure, the same | passed |
| `tests/test_serialize.py::test_subclass_support_unions_with_forward_ref` | `tests/test_serialize.py:1210` | failure: AssertionError: assert {'items': [{}, {}]} == {'items': [{'...'bar_id': 3}]} Differing items: {'items': [{}, {}]} != {'items': [{'bar_id': 1 | failure, the same | passed |
| `tests/test_types.py::test_union_compound_types` | `tests/test_types.py:5526` | failure: UserWarning: Pydantic serializer warnings: PydanticSerializationUnexpectedValue(Expected 'str' - serialized value may not be as expected [fi | failure, the same | passed |

### #13346, caught

From the merge-base to H, 1 commit: "fix: prevent inner unions in collections from incorrectly using top-level strict checking". The changed paths:

| Path | Change | Column |
|---|---|---|
| `pydantic-core/src/serializers/extra.rs` | +6 -0 | none |
| `pydantic-core/src/serializers/type_serializers/dataclass.rs` | +1 -0 | none |
| `pydantic-core/src/serializers/type_serializers/dict.rs` | +8 -2 | none |
| `pydantic-core/src/serializers/type_serializers/list.rs` | +5 -1 | none |
| `pydantic-core/src/serializers/type_serializers/model.rs` | +1 -0 | none |
| `pydantic-core/src/serializers/type_serializers/set_frozenset.rs` | +6 -1 | none |
| `pydantic-core/src/serializers/type_serializers/tuple.rs` | +2 -0 | none |
| `pydantic-core/src/serializers/type_serializers/union.rs` | +1 -1 | none |
| `pydantic-core/tests/serializers/test_union.py` | +53 -0 | none |
| `tests/test_type_adapter.py` | +48 -0 | none |

| Node id | Code at H | Full run at H | Rerun | At M |
|---|---|---|---|---|
| `tests/benchmarks/test_model_serialization.py::test_complex_model_serialization` | `tests/benchmarks/test_model_serialization.py:23` | failure: UserWarning: Pydantic serializer warnings: PydanticSerializationUnexpectedValue(Expected 'int' - serialized value may not be as expected [fi | failure, the same | passed |
| `tests/benchmarks/test_model_serialization.py::test_model_json_serialization` | `tests/benchmarks/test_model_serialization.py:38` | failure: UserWarning: Pydantic serializer warnings: PydanticSerializationUnexpectedValue(Expected 'int' - serialized value may not be as expected [fi | failure, the same | passed |
| `tests/test_root_model.py::test_root_model_dump_with_base_model[BR]` | `tests/test_root_model.py:468` | failure: AssertionError: assert [{}, {}, {'value': 'abc'}] == [1, 2, {'value': 'abc'}] At index 0 diff: {} != 1 Use -v to get more diff | failure, the same | passed |
| `tests/test_root_model.py::test_root_model_dump_with_base_model[RB]` | `tests/test_root_model.py:468` | failure: UserWarning: Pydantic serializer warnings: PydanticSerializationUnexpectedValue(Expected 'RModel' - serialized value may not be as expected | failure, the same | passed |
| `tests/test_serialize.py::test_subclass_support_unions_with_forward_ref` | `tests/test_serialize.py:1210` | failure: AssertionError: assert {'items': [{}, {}]} == {'items': [{'...'bar_id': 3}]} Differing items: {'items': [{}, {}]} != {'items': [{'bar_id': 1 | failure, the same | passed |
| `tests/test_types.py::test_union_compound_types` | `tests/test_types.py:5526` | failure: UserWarning: Pydantic serializer warnings: PydanticSerializationUnexpectedValue(Expected 'str' - serialized value may not be as expected [fi | failure, the same | passed |

### #13502, missed

From the merge-base to H, 1 commit: "Raise TypeError for invalid serializer index keys". The changed paths:

| Path | Change | Column |
|---|---|---|
| `pydantic-core/src/serializers/type_serializers/function.rs` | +5 -4 | none |
| `pydantic-core/tests/serializers/test_functions.py` | +15 -0 | none |
| `tests/test_serialize.py` | +15 -0 | none |

| Node id | Code at H | Full run at H | Rerun | At M |
|---|---|---|---|---|
| `tests/test_docs.py::test_docstrings_examples[pydantic/functional_serializers.py:96-144]` | `tests/test_docs.py:175` | failure: pydantic_core._pydantic_core.PydanticSerializationError: Error calling function 'convert_to_utc': TypeError: 'index_key' must be an 'int', ' | failure, the same | passed |

### #13506, missed

From the merge-base to H, 1 commit: "Raise explicit 'TypeError' on invalid 'index_key' serialization wrap handler". The changed paths:

| Path | Change | Column |
|---|---|---|
| `pydantic-core/src/serializers/type_serializers/function.rs` | +8 -3 | none |
| `tests/test_serialize.py` | +18 -0 | none |

| Node id | Code at H | Full run at H | Rerun | At M |
|---|---|---|---|---|
| `tests/test_docs.py::test_docstrings_examples[pydantic/functional_serializers.py:96-144]` | `tests/test_docs.py:175` | failure: pydantic_core._pydantic_core.PydanticSerializationError: Error calling function 'convert_to_utc': TypeError: 'index_key' is expected to be a | failure, the same | passed |

## mitmproxy

### #8424, missed

From the merge-base to H, 3 commits: "Show HTTP reason phrases for HTTP/2 and HTTP/3 via lookup table (issue #7694)"; "Add statusCodes.ts with HTTP reason phrase lookup table (issue #7694)"; "Add web/gen/status_codes.py to generate TypeScript status code mapping". The changed paths:

| Path | Change | Column |
|---|---|---|
| `web/gen/status_codes.py` | +86 -0 | none |
| `web/src/js/components/FlowView/HttpMessages.tsx` | +12 -1 | none |
| `web/src/js/statusCodes.ts` | +75 -0 | none |

| Node id | Code at H | Full run at H | Rerun | At M |
|---|---|---|---|---|
| `test/mitmproxy/tools/web/test_app.py::test_generated_files[filename4]` | `test/mitmproxy/tools/web/test_app.py:40` | failure: File "/home/sergi/code/distiller-replay/slice-3/mitmproxy/8424/head/web/gen/status_codes.py", line 18 match = re.search(r"RESPONSES\s*=\s*\{ | failure, the same | passed |

`test_generated_files` is parametrized over `web/gen/*.py`, globbed when the
module is collected, and imports each as `web.gen.<name>` and awaits its
`make()`, then compares what it gives with the file that the generator writes.
#8424 adds `web/gen/status_codes.py`, and the full run's failure points at its
line 18. `web/` is outside the pilot's `coverage_source`.

## electricitymaps-contrib

### #8515, caught

From the merge-base to H, 10 commits: "feat(events): degrade gracefully on overlapping or ambiguous end_datetimes"; "Merge remote-tracking branch 'origin/master' into vik/end_date_POC"; "Merge remote-tracking branch 'origin/master' into vik/end_date_POC", and 7 more. The changed paths:

195 paths, 9 of them with a column: `electricitymap/contrib/lib/models/event_lists.py`, `electricitymap/contrib/lib/models/events.py`, `electricitymap/contrib/lib/tests/test_event_lists.py`, `electricitymap/contrib/lib/tests/test_events.py`, `electricitymap/contrib/parsers/BE.py`, `electricitymap/contrib/parsers/ENTSOE.py`, `electricitymap/contrib/parsers/IEMOP.py`, `electricitymap/contrib/parsers/TAIPOWER.py`, `electricitymap/contrib/parsers/tests/test_ENTSOE.py`. Those with no column, by folder, the largest: `electricitymap/contrib/parsers/tests/__snapshots__/` 51, `electricitymap/contrib/parsers/tests/__snapshots__/test_ONS/` 33, `electricitymap/contrib/parsers/tests/__snapshots__/test_MD/` 19, `electricitymap/contrib/parsers/tests/__snapshots__/test_ES/` 13, `electricitymap/contrib/parsers/tests/__snapshots__/test_ENTSOE/` 9, `electricitymap/contrib/parsers/tests/__snapshots__/test_FO/` 9.

| Node id | Code at H | Full run at H | Rerun | At M |
|---|---|---|---|---|
| `electricitymap/contrib/parsers/tests/test_JP_KN.py::test_snapshot_get_image_text_on_real_kepco_gifs` | `electricitymap/contrib/parsers/tests/test_JP_KN.py:41` | failure: FileNotFoundError: [Errno 2] No such file or directory: 'tesseract' | failure, the same | failure: FileNotFoundError: [Errno 2] No such file or directory: 'tesseract' |
| `electricitymap/contrib/parsers/tests/test_JP_KN.py::test_snapshot_reactor_rows_capacity_and_operation_percentage` | `electricitymap/contrib/parsers/tests/test_JP_KN.py:61` | failure: FileNotFoundError: [Errno 2] No such file or directory: 'tesseract' | failure, the same | failure: FileNotFoundError: [Errno 2] No such file or directory: 'tesseract' |

Both tests run the OCR of `JP_KN.get_image_text`, which their docstrings call a
Pillow and tesseract pipeline, over fixture images, with `urlopen` mocked.
Their row at M is `electricitymap/contrib/parsers/JP_KN.py` and the test file,
and no changed path of #8515 has `JP_KN` in it.

## The paths from each change to its failure, 2026-12-03

As the user asked on 2026-12-03 (note 111 of `TASKS.md`): for each of the 70
failed tests left out, the paths by which its pull request's change reaches
its failure, read in the pilot's clone, so that the person who classifies them
can do it from this note, without the reading of the clones that D-035 found
it takes. D-021, D-022, D-034 and D-035 fixed the causes, D-032 the count and
D-036 what each share leads to, all before this section. Like the rest of this
note, it gives no cause and no inference about one: the classification is the
user's (Non-goals), after the Next bet's outcome (D-031).

The rule below was written, and committed, before any clone was opened for
this section and before this note's sections on the runs were read. Before it,
the agent had read only this note's opening paragraphs, its headings, the
first four rows of its classification table and three of its lines, on #4801,
#12840 and #8424, that a search for its headings printed, and what D-034 and
`HANDOFF.md` say of those three pull requests.

### The rule

- What is read: for each record, the pilot's clone,
  `~/code/distiller-pilots/<project>`, at the record's H, at its M and at the
  merge-base, with `git show`, `git grep`, `git diff`, `git log`,
  `git ls-tree`, `git cat-file`, `git rev-parse` and `git merge-base` alone,
  at those commits and never in a working tree; this note's sections on the
  runs; the report's rows, `2026-11-27-slice-3-report.txt`; and, for a
  failure's message or traceback beyond what this note quotes, the run's
  `junit.xml`, `rerun.xml` and `junit-m.xml` in the work directory. Nothing is
  run, built or installed, nothing outside this repository is written, and no
  other pull request's folder is read.
- What is looked for, for each failed test left out, from its node id and the
  frame where its failure's message or traceback puts it:
  1. Files read while the test runs: each file that the test, its fixtures,
     the `conftest.py` files above it or a helper that they call opens or
     lists while the test runs, and how it finds the file: a fixed path, a
     path built from the test's parameters, a directory listing, a glob or a
     registry; whether the file is among the record's changed paths, and
     whether M holds it.
  2. Changed Python code that the test runs: each changed Python file whose
     code the test runs while it runs, its own module included, through an
     import or a call; which of the changed lines the reading shows it
     reaches; and whether the file is in the test's row at M, only in other
     tests' rows, import-only, or has no column, as the report and the record
     give.
  3. Changes that reach the test at import or collection: changed code that
     runs, or changed files that are read, when the test's module or a module
     that it imports is imported or collected, such as module-level
     statements, class bodies, decorators, parametrizations, registries filled
     at import and `conftest.py` hooks.
  4. Native code: changed sources that are not Python and that the
     environment's build compiles, such as Rust or C, and how the test reaches
     the built module.
  5. Other tests: what the failure's message or traceback shows of state that
     another test left behind, such as a thread, a file or a global, and which
     test, as far as the run's files show it.
  6. Outcomes elsewhere, as this note gives them: whether the test failed
     again in the rerun at H, and whether it failed at M.
- How it is written: for each record, in this note's order, the paths that its
  failed tests share, then those that only some of them have, each with the
  file and the lines where it was read, at H unless it says M or the
  merge-base. A path that the reading shows is FACT. Where reading alone
  cannot tell whether a path is taken while the test runs, as for a branch on
  a value known only then, the note says what the code shows and that the
  reading does not settle it; a path that the reading suggests and does not
  show is marked INFERENCE. Where no path of a kind is found, the note says
  what was looked at.
- What is not done: no cause is given or suggested, no path is called the main
  one, the paths are not counted by kind, and the classification table below
  stays empty.

Read on 2026-12-03. The numbers 1 to 6 below are the rule's kinds of path.
Beyond what the rule lists, the agent also read two pilot configurations,
`pilots/mitmproxy.toml` and `pilots/pydantic.toml`, for how their
environments are built and their suites run.

### Common to pydantic's records

- pydantic builds each model's validator and serializer in
  `complete_model_class`, in `pydantic/_internal/_model_construction.py`: it
  cleans the core schema with `GenerateSchema.clean_schema` (line 683 at
  #12294's head) and gives it to `create_schema_validator` and
  `SchemaSerializer` (lines 696 and 706), which build objects of the extension
  module `pydantic_core._pydantic_core`. A model that a test module defines at
  its top level is built when the module is imported, at collection; one that
  a test defines in its body is built while the test runs. Validating and
  serializing then run that module's code.
- `tests/test_docs.py` (lines 151, 165 and 189 at #12731's head):
  `find_examples` reads each example from the file that its id names when the
  module is collected, and the test runs the example's code with
  `run_print_check`, which compares what the code prints with the example's
  comments. None of the examples that fail below opens a file: `open(`,
  `Path(`, `read_text` and `read_bytes` appear in none of them.
- No failed test left out of pydantic's records imports a test module that its
  pull request changed, of pydantic or of pydantic-core: a search of `tests/`
  and `pydantic-core/tests/` at each head for imports of those modules found
  none. No record changes a `conftest.py`.

### zha-device-handlers #4801

- 1: none. The only changed path, `zhaquirks/tuya/ts0726.py`, is a module,
  which the test's module imports at collection (3).
- 3: `tests/test_tuya_spells.py` calls `zhaquirks.setup()` at its top level
  (line 27), which imports every module that `pkgutil.walk_packages` lists in
  the package's directory (`zhaquirks/__init__.py`, lines 476 to 488),
  `zhaquirks.tuya.ts0726` among them at H. Imported, `ts0726.py` defines
  `TuyaTS0726OnOffCluster` (lines 43 to 68) and two quirks, `TuyaTS0726_1Gang`
  and `TuyaTS0726_2Gang` (lines 71 and 129), both `EnchantedDevice`s whose
  replacement puts that cluster on endpoint 1, and on endpoint 2 in the
  2-gang. The test's module then builds `ENCHANTED_QUIRKS` at its top level
  (lines 67 to 76), from every `EnchantedDevice` in zigpy's
  `DEVICE_REGISTRY.registry_v1`. That zigpy registers a quirk class when it is
  defined is zigpy's code, outside the clone, not read (INFERENCE). M does not
  hold `ts0726.py`, so it has no column.
- 2: the test builds a device from each quirk of `ENCHANTED_QUIRKS` (line 86)
  and awaits its `apply_custom_configuration()` (line 91), with
  `zigpy.zcl.Cluster.request` replaced by one `AsyncMock` (lines 81 to 83);
  it then asserts that the mock was called as many times as the device has
  spells enabled (line 104) and resets it (line 124).
  `BaseEnchantedDevice.apply_custom_configuration`
  (`zhaquirks/tuya/__init__.py`, lines 571 to 580) casts the spells and then
  awaits `super().apply_custom_configuration()`, under the comment "also apply
  custom configuration to clusters if defined"; the added
  `TuyaTS0726OnOffCluster.apply_custom_configuration` (`ts0726.py`, lines 58
  to 68) awaits `self.write_attributes({"operation_mode": 0})` before its own
  `super()` call. The failure, `assert 2 == 1` at line 104, comes from a
  device with one spell enabled whose mock counted two calls; the traceback
  does not name the quirk. That zigpy's `BaseCustomDevice` calls
  each cluster's `apply_custom_configuration`, and that `write_attributes`
  sends its request through the mocked `Cluster.request`, is zigpy's code,
  not read (INFERENCE).
- 4: none: the changed path is Python.
- 5: none: the mock is the test's own, and the traceback shows no other
  test's state.
- 6: failed again in the rerun; passed at M, where `ENCHANTED_QUIRKS` cannot
  hold the TS0726 quirks.

### zha-device-handlers #5200

- 1: none. The only changed path, `zhaquirks/sonoff/s60zbtpf.py`, is a
  module, which the tests' module imports at collection (3).
- 3: `tests/test_sonoff_s60zbtpf.py` imports `zhaquirks.sonoff.s60zbtpf`
  (line 10) and calls `zhaquirks.setup()` (line 16), both at its top level.
  #5200's change runs then: the new class `SonoffEwelinkCluster` (lines 54 to
  68 at H), and, in the chain that builds `s60_base_quirk` (lines 98 to 116),
  `.replaces(SonoffS60OnOff)` and `.replaces(SonoffS60ElectricalMeasurement)`
  (lines 101 and 102), `.replaces(SonoffEwelinkCluster, endpoint_id=1)` (103)
  and `.switch(...)` (104 to 110). The comment above it (96 and 97) says that
  the base "is only cloned from, never added to the registry itself". The two
  quirks added to the registry clone it: the one for firmware before 0x2003
  (lines 118 to 126), which adds the same two replacements itself, and the one
  for 0x2003 and later (128 to 133), which adds none. `QuirkBuilder.clone`
  (`zhaquirks/builder/builder.py`, lines 1132 to 1138) deep-copies the
  builder, so at H the second quirk holds the base's replacements of the
  OnOff and ElectricalMeasurement clusters; at M the base held neither.
- 2: while the tests run, the fixture `zigpy_device_from_v2_quirk`
  (`tests/conftest.py`, lines 167 to 238) builds a device that reports the
  firmware version of the test's parameters and calls
  `DEVICE_REGISTRY.resolve(raw_device)` (line 238), which picks among the
  quirks registered at import; the test then asserts (line 57) that the OnOff
  cluster is a `SonoffS60OnOff` exactly when the power fix applies, which its
  parameters say it does not for 8195, `S60_POWER_FIX_FW_VERSION`, and 8196.
  The reading shows no changed line that runs while the tests run: the added
  class has no method, and the rest of the change is top-level code.
  `SonoffS60OnOff._update_attribute` (lines 32 to 51), which #5200 does not
  change, runs if an attribute of that cluster is updated, which the reading
  does not settle. `s60zbtpf.py` has a column at M: the record lists it
  neither as having no column nor as import-only, and both tests' row is
  `zhaquirks/device.py` alone, so it is only in other tests' rows.
- 4: none: the changed path is Python.
- 5: none: the traceback shows no other test's state.
- 6: both failed again in the rerun and passed at M.

### pydantic #12294

- 1: none. Of the 49 changed paths, 47 are Rust sources, one is a test module
  of pydantic-core, and `pydantic/_internal/_generate_schema.py` is a module
  (2, 3).
- 3: the 9 tests of `tests/test_deprecated.py` use `SimpleModel`, defined at
  the module's top level (line 664), and `test_model_eq_extra_forbid` uses
  `ModelNoExtra`, made with `create_model` at the top level of
  `tests/benchmarks/test_model_eq.py` (lines 3 to 7): both are built when
  their module is imported, by `complete_model_class` (above). Its call to
  `clean_schema` runs #12294's change to it (lines 704 to 713 at H): unless a
  deferred discriminator was met, it no longer runs `finalize_schema`, and
  wraps the schema in a `definitions_schema` when there are definitions; the
  validator and serializer are then built from the Rust sources that #12294
  changes, 47 files under `pydantic-core/src/validators/`, from its commit
  "import definition inlining patch from `pydantic-core`".
  `_generate_schema.py` has a column at M (the record's `no_column` holds the
  other 48 paths and its `import_only` is empty), and none of the 10 tests'
  rows at M holds it (the report).
- 2 and 4: while they run, six of the tests make an instance,
  `SimpleModel(x=1)` or `ModelNoExtra()`, which runs `BaseModel.__init__` and
  with it the model's validator, an object of the extension module; the other
  four look up `parse_obj`, `parse_file`, `construct` and `validate` on
  `SimpleModel`, which `pydantic/main.py` defines on `BaseModel` at H (lines
  1411, 1479, 1526 and 1648). The six end with `AttributeError: __init__` at
  the test's own line: pytest leaves out the frame of `BaseModel.__init__`,
  which sets `__tracebackhide__` (`main.py`, line 262), so the traceback does
  not show where the error was raised. The four end in the metaclass's
  `__getattr__` (`_model_construction.py`, lines 291 to 296), which raises
  `AttributeError` for a name that the lookup on the class did not find, so
  that `pytest.warns` reports `DID NOT WARN`. Why the lookups did not find
  what `main.py` defines, the reading does not settle. The Rust diff, 969
  lines added and 35 removed, has no line that names `__init__`, `getattr`,
  `setattr` or `__dict__`. `test_model_eq_extra_forbid` also reports, at its
  teardown, that its benchmark fixture was not used.
- 5: the tracebacks show no other test's state. In the full run 94 tests
  failed, in 20 modules; in the rerun of its failed tests 71 of 92 failed
  again, these 10 among them.
- 6: all 10 failed again in the rerun and passed at M.

### pydantic #12731

- 4: #12731 changes two lines of `TaggedUnionValidator`
  (`pydantic-core/src/validators/union.rs`, lines 387 to 396 at H): when the
  member that a tag selects fails, its error's outer location is the member
  validator's name, `validator.get_name()`, where it was the tag. Each of the
  21 tests validates, through a model, a `TypeAdapter`, `validate_call` or an
  example, a schema that holds a tagged union, and each failure shows that
  location. Of the 17 of `tests/test_discriminated_union.py`,
  `tests/test_types.py` and `tests/test_validate_call.py`, 16 expect the tag
  in an error's `loc` and get the member's name, such as
  `('pet', 'Lizard', 'm')` for `('pet', 'lizard', 'm')`,
  `('items', 0, 'B', 'b_field')`,
  `('items', 0, 'function-after[check_b(), B]', 'b_field')`,
  `('x', 'DiscriminatedModel', ...)` and `('dict[str,...]', 'a', ...)`, and
  `test_generic` expects a message with `result.Success.data` and gets
  `result.Success[str].data`; the 4 of
  `tests/test_docs.py` print `pet.Dog.barks` for `pet.dog.barks`,
  `pet.tagged-union[BlackCat,WhiteCat]` for `pet.cat`,
  `x.DiscriminatedModel.x` for `x.model.x`, and
  ``j.`dict[str,...]`.a`` for `j.dict.a`.
- 1, 2 and 3: none. The other changed path,
  `pydantic-core/tests/validators/test_tagged_union.py`, is a test module that
  no failing test imports.
- 5: none: the tracebacks show no other test's state.
- 6: all 21 failed again in the rerun and passed at M.

### pydantic #12831

- 4: #12831 changes `TaggedUnionValidator` in `union.rs` (lines 361 to 406
  at H): for a callable discriminator, `find_call_validator` gets
  `use_tag_as_loc` false, and the selected member's error keeps its location
  with no tag added. Both tests run an example that prints the error of a
  union with a callable discriminator: `docs/concepts/unions.md:497-589`
  prints `x.x.x` for `x.model.x.model.x`, and the docstring example
  `pydantic/types.py:3194-3219` prints `j.a.b` for `j.dict.a.dict.b`.
- 1, 2 and 3: none. The other changed paths are test modules,
  `pydantic-core/tests/validators/test_tagged_union.py`,
  `tests/test_discriminated_union.py` and `tests/test_types.py`, which
  `tests/test_docs.py` does not import.
- 5: none. 6: both failed again in the rerun and passed at M.

### pydantic #12840

- 1: `test_public_internal` (`tests/test_exports.py`, from line 33) lists
  `pydantic/*.py` and `pydantic/experimental/*.py` with `Path.glob` while it
  runs (lines 57 and 58), and executes each file not named `__init__.py` and
  not starting with `_` whose module is not imported yet, with
  `spec_from_file_location` and `exec_module` (lines 43 to 47), giving up
  only at an `ImportError` (lines 48 and 49). At H the listing holds the two
  files that #12840 adds, `pydantic/models.py` and `pydantic/pydantic.py`,
  which M does not hold, so neither has a column.
- 2: the traceback ends at `pydantic/models.py`, line 1,
  `class ElegantClass(BaseModel):`, with `NameError: name 'BaseModel' is not
  defined`: the file imports nothing, and a `NameError` is not an
  `ImportError`. Whether the test reached `pydantic/pydantic.py`, which the
  listing holds too, the traceback does not show.
- 3: none: the listing is in the test's body.
- 4: none: both files are Python. 5: none.
- 6: failed again in the rerun and passed at M.

### pydantic #12873

- 2 and 3: each of the 13 tracebacks goes through `GenerateJsonSchema.__init__`
  (`pydantic/json_schema.py`, line 301), which maps each value of
  `CoreSchemaOrFieldType` to a method (`build_schema_type_to_method`, lines
  326 to 348) and raises `TypeError` for a value whose `<value>_schema` method
  `GenerateJsonSchema` lacks. `CoreSchemaOrFieldType` is built at the top
  level of `json_schema.py` (line 69) from `core_schema.CoreSchemaType`, a
  `Literal` to which #12873 adds `'return-as-is'` (line 4206 of
  `pydantic-core/python/pydantic_core/core_schema.py` at H), at that module's
  top level, which runs when it is imported. #12873 adds no
  `return_as_is_schema` to `GenerateJsonSchema` and does not change
  `json_schema.py`. The tests reach `GenerateJsonSchema.__init__` while they
  run, from their own calls that generate a JSON schema, such as
  `model_json_schema` and `TypeAdapter.json_schema`.
  `pydantic-core/python/` is outside the pilot's coverage source, so
  `core_schema.py`, and `pydantic_core/__init__.py`, where #12873 adds
  `ReturnAsIs = Sentinel('ReturnAsIs')` at the top level, have no column.
  `_generate_schema.py` imports `ReturnAsIs` (line 50) and gains, in
  `match_type` (from line 1021), `if obj is ReturnAsIs: return
  core_schema.return_as_is_schema()` (lines 1070 and 1071); the tracebacks do
  not go through it. It has a column at M, and none of the 13 tests' rows
  holds it (the report).
- 4: the Rust change adds a serializer for `return-as-is` schemas
  (`return_as_is.rs`, 60 lines, registered in `type_serializers/mod.rs` and
  `shared.rs`); the tracebacks end in Python, in
  `build_schema_type_to_method`.
- 1: none: the changed paths are Python modules, Rust sources and test
  modules of pydantic-core, which the tests do not open.
- 5: none. 6: all 13 failed again in the rerun and passed at M.

### pydantic #12944

- 4: #12944 changes two Rust serializers: `GeneralFieldsSerializer`'s
  `extract_dicts` (`pydantic-core/src/serializers/fields.rs`, from line 135
  at H) now takes a `(main_dict, extra_dict)` tuple whatever its mode, and
  `ModelSerializer` (`type_serializers/model.rs`, from line 249) now passes
  the model's `__pydantic_extra__` along when the schema allows no extra but
  the model holds some and is an instance of the expected class. The test
  (`tests/test_serialize.py`, lines 45 to 57) defines, in its body, `Parent`
  with no extra and `Child(Parent)` with `extra='allow'`, and dumps a `Model`
  whose `inner: Parent` holds `Child(x=1, y=2)`: it gets
  `{'inner': {'x': 1, 'y': 2}}` where it expects `{'inner': {'x': 1}}`.
- 1, 2 and 3: none. The other changed paths are test modules,
  `pydantic-core/tests/serializers/test_model.py` and `tests/test_main.py`,
  which `tests/test_serialize.py` does not import.
- 5: none. 6: failed again in the rerun and passed at M.

### pydantic #13344

- 4: #13344 changes the serializers of dicts, lists, sets and frozensets, and
  tuples (`dict.rs`, `list.rs`, `set_frozenset.rs` and `tuple.rs`, under
  `pydantic-core/src/serializers/type_serializers/`): each item that they
  serialize gets the check level `SerCheck::None`.
  `test_subclass_support_unions_with_forward_ref` (`tests/test_serialize.py`,
  line 1221) gets `{'items': [{}, {}]}` where it expects
  `{'items': [{'bar_id': 1}, {'bar_id': 3}]}`, and `test_union_compound_types`
  (`tests/test_types.py`) ends with a `UserWarning` of serializer warnings,
  `Expected 'str'` for `field_name='values', input_value=['pika']`, at the
  serializer's call in `model_dump` (`pydantic/main.py`, line 503).
- 1, 2 and 3: none. The other changed path, `tests/test_type_adapter.py`, is
  a test module that neither failing test's module imports.
- 5: none. 6: both failed again in the rerun and passed at M.

### pydantic #13345 and #13346

The two records have one head and one M, so one change and the same failures:
what follows holds for each, 6 tests in each.

- 4: they change the same four serializers of collections as #13344, giving
  each item `SerCheck::None`, and add a flag, `in_collection`, to the
  serialization state (`pydantic-core/src/serializers/extra.rs`), set for
  each item of a dict, list, set, frozenset or tuple and cleared inside a
  model or a dataclass (`model.rs`, `dataclass.rs`), and in
  `type_serializers/union.rs` the condition `state.check == SerCheck::None`
  becomes `state.check == SerCheck::None && !state.in_collection`; the flag's
  comment says that it keeps inner unions from treating themselves as
  top-level unions. The two
  benchmarks of `tests/benchmarks/test_model_serialization.py`,
  `test_root_model_dump_with_base_model[RB]` and `test_union_compound_types`
  end with a `UserWarning` of serializer warnings in `model_dump` or
  `model_dump_json` (`pydantic/main.py`, lines 503 and 570), such as
  `Expected 'int'` for `input_value=2.2`;
  `test_root_model_dump_with_base_model[BR]` gets `[{}, {}, {'value': 'abc'}]`
  for `[1, 2, {'value': 'abc'}]`; and
  `test_subclass_support_unions_with_forward_ref` gets `{'items': [{}, {}]}`,
  as at #13344.
- 1, 2 and 3: none. The other changed paths,
  `pydantic-core/tests/serializers/test_union.py` and
  `tests/test_type_adapter.py`, are test modules that no failing test's
  module imports.
- 5: none. 6: all 6 failed again in the rerun and passed at M, in both
  records.

### pydantic #13502 and #13506

Both leave out the same test, the docstring example
`pydantic/functional_serializers.py:96-144`, at their own heads, with one M.

- 4: both change `SerializationCallable.__call__`, the `handler` that a wrap
  serializer gets, in
  `pydantic-core/src/serializers/type_serializers/function.rs`, whose
  signature is `(value, index_key=None)` (lines 461 to 467 at #13502's
  head). At #13502's head it raises `TypeError`, "`index_key` must be an
  `int`, `str` or `None`", when `index_key` is neither an `int` nor a `str`
  (lines 474 to 477); at #13506's head it raises "'index_key' is expected to
  be an integer or a string, got ..." (lines 476 to 488). At M, any other
  `index_key` went to the key filter. The example's `convert_to_utc` calls
  `handler(value, info)` (line 109 of the file), so its `SerializationInfo`
  is the `index_key`, and `model_dump` ends with
  `PydanticSerializationError: Error calling function 'convert_to_utc':
  TypeError: ...`.
- 1: the test runs the example's code, which `find_examples` read from
  `pydantic/functional_serializers.py` at collection; neither pull request
  changes that file.
- 2 and 3: none. The other changed paths,
  `pydantic-core/tests/serializers/test_functions.py` (#13502) and
  `tests/test_serialize.py` (both), are test modules that `tests/test_docs.py`
  does not import.
- 5: none. 6: failed again in the rerun and passed at M, in both records.

### mitmproxy #8424

- 1 and 3: `test_generated_files` is parametrized over `web/gen/*.py`, listed
  with `Path.glob` when its module is collected
  (`test/mitmproxy/tools/web/test_app.py`, line 39), and its ids,
  `filename0` and on, follow the listing's order. `web/gen/` holds five `.py`
  files at M and six at H, where #8424 adds `status_codes.py`, which M does
  not hold; in the full run at H, `filename4` is `web/gen/status_codes.py`,
  as the traceback's `filename` shows. Which file `filename4` was at M, the
  run's files do not show.
- 2: while the test runs, line 41 imports the file as
  `web.gen.status_codes`; the import reads and compiles it, and the
  compilation fails at line 18, `match = re.search(r"RESPONSES\s*=\s*\{(.*?)`,
  whose string the line's end leaves open:
  `SyntaxError: unterminated string literal`. No line of the file runs. The
  test's next lines, which await the module's `make()` and read the file that
  its `filename` names (lines 42 and 43), are not reached; the added module
  defines neither `make` nor `filename`. `web/` is outside the pilot's
  coverage source, `mitmproxy`.
- 4: none. The other changed paths are TypeScript,
  `web/src/js/statusCodes.ts`, which #8424 adds, and
  `web/src/js/components/FlowView/HttpMessages.tsx`; the pilot's environment
  is built by one `uv sync` (`pilots/mitmproxy.toml`), and the test reads
  neither before it fails.
- 5: none. 6: failed again in the rerun and passed at M.

### electricitymaps-contrib #8515

- 1: the tests read fixture images and `live_unten.html` from
  `electricitymap/contrib/parsers/tests/mocks/JP-KN/`, through
  `importlib.resources` (`test_JP_KN.py`, lines 12, 25, 26 and 70), and the
  `snapshot` fixture's file for their module is
  `__snapshots__/test_JP_KN.ambr`: none of them is among the 195 changed
  paths. The changed snapshot files include `test_JP.ambr` and
  `test_JP_KY.ambr`, other modules' files, and no changed path has `JP-KN`
  or `JP_KN` in it. The two `conftest.py` files at H,
  `electricitymap/contrib/parsers/tests/conftest.py` and
  `electricitymap/contrib/capacity_parsers/tests/conftest.py`, are not among
  them either.
- 3: the tests' module imports `electricitymap.contrib.parsers.JP_KN` at its
  top level (line 6), which imports `.JP` (`JP_KN.py`, line 16), which
  imports `electricitymap.contrib.lib.models.event_lists` (`JP.py`, lines 13
  to 16) and `electricitymap.contrib.lib.models.events` (line 17), unless
  another module imported them first. Both are among #8515's changed paths,
  with a column, and in neither test's row at M. Their changes are in the
  bodies of their classes and include statements that run when the classes
  are defined, at import: new base classes of list types, such as
  `NonOverlappingEventList[TotalProduction]`, a field
  `end_datetime: dt.datetime | None = None`, and the definitions of new
  methods.
- 2: while they run, the tests call `get_image_text` (`JP_KN.py`, lines 63
  to 78), `extract_capacity` (81 to 92) and `extract_operation_percentage`
  (95 to 110), and the reading shows no call from them into `JP.py`,
  `event_lists.py` or `events.py`: `JP_KN.py` calls `JP`'s
  `fetch_production` only in its own `fetch_production` (line 39). Both
  tests fail in `get_image_text`, at line 77, `image_to_string(img,
  lang=lang)`, where pytesseract starts the program `tesseract` with
  `subprocess` and gets `FileNotFoundError: [Errno 2] No such file or
  directory: 'tesseract'`.
- 4: none: the changed paths are Python modules and snapshot files.
- 5: none: the tracebacks show no other test's state.
- 6: both failed again in the rerun, and failed at M with the same
  `FileNotFoundError`.

## The classification

Classified by the user on 2026-12-08 (D-042), one row for each failed test
left out of each record, as D-021 counts them, by D-021's causes as D-022,
D-034 and D-035 apply them. The user classified them from this note, with its
paths from each change to its failure, and from the pilots' clones, on a page
that the agent built from them, the records, the report and the rules; the
agent gave no cause. These 70 and the window's 14 are the share's 84 (D-032).
The reasons are the user's, translated from Spanish.

| # | Run | Node id | Cause | Why |
|---|---|---|---|---|
| 1 | zha-device-handlers #4801 | `tests/test_tuya_spells.py::test_tuya_spell` | C | At collection, `zhaquirks.setup()` imports, through `pkgutil.walk_packages`, the new Python module `zhaquirks/tuya/ts0726.py`, which M lacks. `ENCHANTED_QUIRKS` is built from `DEVICE_REGISTRY.registry_v1`. The test counts two requests for a device with a single spell. The new cluster's extra write of `operation_mode` explains the count, although the traceback does not identify which device made the second request. |
| 2 | zha-device-handlers #5200 | `tests/test_sonoff_s60zbtpf.py::test_sonoff_plug_quirk_selection[8195-False]` | O | Importing `zhaquirks/sonoff/s60zbtpf.py` adds the cluster replacements to the base builder. The profile for firmware 8195 and up inherits them when it clones it. With firmware 8195, `DEVICE_REGISTRY.resolve` thus returns a `SonoffS60OnOff`, and the check that expected `False` fails. At M the module was covered in other tests. This test uses the profile that was registered at import. |
| 3 | zha-device-handlers #5200 | `tests/test_sonoff_s60zbtpf.py::test_sonoff_plug_quirk_selection[8196-False]` | O | Importing `zhaquirks/sonoff/s60zbtpf.py` adds the cluster replacements to the base builder. The profile for firmware 8195 and up inherits them when it clones it. With firmware 8196, `DEVICE_REGISTRY.resolve` thus returns a `SonoffS60OnOff`, and the check that expected `False` fails. At M the module was covered in other tests. This test uses the profile that was registered at import. |
| 4 | pydantic #12294 | `tests/benchmarks/test_model_eq.py::test_model_eq_extra_forbid` | O | `ModelNoExtra()` fails with an `AttributeError` on `__init__` before the models are compared. Importing the test module builds `ModelNoExtra` with the changed `clean_schema` of `_generate_schema.py`, measured in other tests at M. The instance uses pydantic-core's native validator, whose Rust code changed too. The traceback does not identify the statement that caused the error. |
| 5 | pydantic #12294 | `tests/test_deprecated.py::test_construct` | O | Looking up `SimpleModel.construct`, the metaclass's `__getattr__` raises an `AttributeError`, and `pytest.warns` records that the deprecation warning was missing. Importing the test module builds `SimpleModel` with the changed `clean_schema` of `_generate_schema.py`, measured at M, and with the Rust validator, changed too. The traceback does not make clear why looking up a method defined in `BaseModel` fails. |
| 6 | pydantic #12294 | `tests/test_deprecated.py::test_copy_and_set_values` | O | `SimpleModel(x=1)` fails with an `AttributeError` on `__init__` before `_copy_and_set_values` is called. Importing the test module builds `SimpleModel` with the changed `clean_schema` of `_generate_schema.py`, measured in other tests at M. The instance uses pydantic-core's native validator, whose Rust code changed too. The traceback does not identify the statement that caused the error. |
| 7 | pydantic #12294 | `tests/test_deprecated.py::test_dict` | O | `SimpleModel(x=1)` fails with an `AttributeError` on `__init__` before `dict` is called. Importing the test module builds `SimpleModel` with the changed `clean_schema` of `_generate_schema.py`, measured in other tests at M. The instance uses pydantic-core's native validator, whose Rust code changed too. The traceback does not identify the statement that caused the error. |
| 8 | pydantic #12294 | `tests/test_deprecated.py::test_get_value` | O | `SimpleModel(x=1)` fails with an `AttributeError` on `__init__` before `_get_value` is called. Importing the test module builds `SimpleModel` with the changed `clean_schema` of `_generate_schema.py`, measured in other tests at M. The instance uses pydantic-core's native validator, whose Rust code changed too. The traceback does not identify the statement that caused the error. |
| 9 | pydantic #12294 | `tests/test_deprecated.py::test_json` | O | `SimpleModel(x=1)` fails with an `AttributeError` on `__init__` before `json` is called. Importing the test module builds `SimpleModel` with the changed `clean_schema` of `_generate_schema.py`, measured in other tests at M. The instance uses pydantic-core's native validator, whose Rust code changed too. The traceback does not identify the statement that caused the error. |
| 10 | pydantic #12294 | `tests/test_deprecated.py::test_json_schema` | O | `SimpleModel(x=1)` fails with an `AttributeError` on `__init__` before `schema` is called. Importing the test module builds `SimpleModel` with the changed `clean_schema` of `_generate_schema.py`, measured in other tests at M. The instance uses pydantic-core's native validator, whose Rust code changed too. The traceback does not identify the statement that caused the error. |
| 11 | pydantic #12294 | `tests/test_deprecated.py::test_parse_file` | O | Looking up `SimpleModel.parse_file`, the metaclass's `__getattr__` raises an `AttributeError`, and `pytest.warns` records that the deprecation warning was missing. Importing the test module builds `SimpleModel` with the changed `clean_schema` of `_generate_schema.py`, measured at M, and with the Rust validator, changed too. The traceback does not make clear why looking up a method defined in `BaseModel` fails. The JSON file is written to the test's temporary directory, and the error comes before it is read. |
| 12 | pydantic #12294 | `tests/test_deprecated.py::test_parse_obj` | O | Looking up `SimpleModel.parse_obj`, the metaclass's `__getattr__` raises an `AttributeError`, and `pytest.warns` records that the deprecation warning was missing. Importing the test module builds `SimpleModel` with the changed `clean_schema` of `_generate_schema.py`, measured at M, and with the Rust validator, changed too. The traceback does not make clear why looking up a method defined in `BaseModel` fails. |
| 13 | pydantic #12294 | `tests/test_deprecated.py::test_validate` | O | Looking up `SimpleModel.validate`, the metaclass's `__getattr__` raises an `AttributeError`, and `pytest.warns` records that the deprecation warning was missing. Importing the test module builds `SimpleModel` with the changed `clean_schema` of `_generate_schema.py`, measured at M, and with the Rust validator, changed too. The traceback does not make clear why looking up a method defined in `BaseModel` fails. |
| 14 | pydantic #12731 | `tests/test_discriminated_union.py::test_callable_discriminated_union_recursive` | O | The change to the Rust validator `TaggedUnionValidator` (`pydantic-core/src/validators/union.rs`) makes the error's location hold the name of the selected member, from `validator.get_name()`. The recursive error's location holds `DiscriminatedModel` twice where the tag `model` was expected. |
| 15 | pydantic #12731 | `tests/test_discriminated_union.py::test_discriminated_annotated_union` | O | The change to the Rust validator `TaggedUnionValidator` (`pydantic-core/src/validators/union.rs`) makes the error's location hold the name of the selected member, from `validator.get_name()`. For the required field `dog_name`, the test expects `('pet', 'dog', 'dog_name')` and gets `('pet', 'Dog', 'dog_name')`. |
| 16 | pydantic #12731 | `tests/test_discriminated_union.py::test_discriminated_union_validation[discriminator-discriminator]` | O | The change to the Rust validator `TaggedUnionValidator` (`pydantic-core/src/validators/union.rs`) makes the error's location hold the name of the selected member, from `validator.get_name()`. For this combination of discriminators, the required field `m` gives `('pet', 'Lizard', 'm')`, and the assertion expects `('pet', 'lizard', 'm')`. |
| 17 | pydantic #12731 | `tests/test_discriminated_union.py::test_discriminated_union_validation[discriminator-field_discriminator]` | O | The change to the Rust validator `TaggedUnionValidator` (`pydantic-core/src/validators/union.rs`) makes the error's location hold the name of the selected member, from `validator.get_name()`. For this combination of discriminators, the required field `m` gives `('pet', 'Lizard', 'm')`, and the assertion expects `('pet', 'lizard', 'm')`. |
| 18 | pydantic #12731 | `tests/test_discriminated_union.py::test_discriminated_union_validation[discriminator-field_str]` | O | The change to the Rust validator `TaggedUnionValidator` (`pydantic-core/src/validators/union.rs`) makes the error's location hold the name of the selected member, from `validator.get_name()`. For this combination of discriminators, the required field `m` gives `('pet', 'Lizard', 'm')`, and the assertion expects `('pet', 'lizard', 'm')`. |
| 19 | pydantic #12731 | `tests/test_discriminated_union.py::test_discriminated_union_validation[field_discriminator-discriminator]` | O | The change to the Rust validator `TaggedUnionValidator` (`pydantic-core/src/validators/union.rs`) makes the error's location hold the name of the selected member, from `validator.get_name()`. For this combination of discriminators, the required field `m` gives `('pet', 'Lizard', 'm')`, and the assertion expects `('pet', 'lizard', 'm')`. |
| 20 | pydantic #12731 | `tests/test_discriminated_union.py::test_discriminated_union_validation[field_discriminator-field_discriminator]` | O | The change to the Rust validator `TaggedUnionValidator` (`pydantic-core/src/validators/union.rs`) makes the error's location hold the name of the selected member, from `validator.get_name()`. For this combination of discriminators, the required field `m` gives `('pet', 'Lizard', 'm')`, and the assertion expects `('pet', 'lizard', 'm')`. |
| 21 | pydantic #12731 | `tests/test_discriminated_union.py::test_discriminated_union_validation[field_discriminator-field_str]` | O | The change to the Rust validator `TaggedUnionValidator` (`pydantic-core/src/validators/union.rs`) makes the error's location hold the name of the selected member, from `validator.get_name()`. For this combination of discriminators, the required field `m` gives `('pet', 'Lizard', 'm')`, and the assertion expects `('pet', 'lizard', 'm')`. |
| 22 | pydantic #12731 | `tests/test_discriminated_union.py::test_discriminated_union_validation[field_str-discriminator]` | O | The change to the Rust validator `TaggedUnionValidator` (`pydantic-core/src/validators/union.rs`) makes the error's location hold the name of the selected member, from `validator.get_name()`. For this combination of discriminators, the required field `m` gives `('pet', 'Lizard', 'm')`, and the assertion expects `('pet', 'lizard', 'm')`. |
| 23 | pydantic #12731 | `tests/test_discriminated_union.py::test_discriminated_union_validation[field_str-field_discriminator]` | O | The change to the Rust validator `TaggedUnionValidator` (`pydantic-core/src/validators/union.rs`) makes the error's location hold the name of the selected member, from `validator.get_name()`. For this combination of discriminators, the required field `m` gives `('pet', 'Lizard', 'm')`, and the assertion expects `('pet', 'lizard', 'm')`. |
| 24 | pydantic #12731 | `tests/test_discriminated_union.py::test_discriminated_union_validation[field_str-field_str]` | O | The change to the Rust validator `TaggedUnionValidator` (`pydantic-core/src/validators/union.rs`) makes the error's location hold the name of the selected member, from `validator.get_name()`. For this combination of discriminators, the required field `m` gives `('pet', 'Lizard', 'm')`, and the assertion expects `('pet', 'lizard', 'm')`. |
| 25 | pydantic #12731 | `tests/test_discriminated_union.py::test_generic` | O | The change to the Rust validator `TaggedUnionValidator` (`pydantic-core/src/validators/union.rs`) makes the error's location hold the name of the selected member, from `validator.get_name()`. The test's regular expression looks for `result.Success.data`, and the message for `Container[str]` holds `result.Success[str].data`. |
| 26 | pydantic #12731 | `tests/test_discriminated_union.py::test_sequence_discriminated_union_validation` | O | The change to the Rust validator `TaggedUnionValidator` (`pydantic-core/src/validators/union.rs`) makes the error's location hold the name of the selected member, from `validator.get_name()`. For the first item of `items`, the location obtained is `('items', 0, 'B', 'b_field')`, and the expected one uses the tag `'b'`. |
| 27 | pydantic #12731 | `tests/test_discriminated_union.py::test_sequence_discriminated_union_validation_with_validator` | O | The change to the Rust validator `TaggedUnionValidator` (`pydantic-core/src/validators/union.rs`) makes the error's location hold the name of the selected member, from `validator.get_name()`. For the first item of `items`, the location holds `'function-after[check_b(), B]'` where the test expects the tag `'b'`. |
| 28 | pydantic #12731 | `tests/test_discriminated_union.py::test_union_in_submodel` | O | The change to the Rust validator `TaggedUnionValidator` (`pydantic-core/src/validators/union.rs`) makes the error's location hold the name of the selected member, from `validator.get_name()`. In the submodel's error, the location holds `'UnionModel1'` where the test expects the numeric tag `1`. |
| 29 | pydantic #12731 | `tests/test_docs.py::test_docs_examples[docs/concepts/unions.md:200-237]` | O | The change to the Rust validator `TaggedUnionValidator` (`pydantic-core/src/validators/union.rs`) makes the error's location hold the name of the selected member, from `validator.get_name()`. The example of `unions.md` expects to print `pet.dog.barks` and gets `pet.Dog.barks`. |
| 30 | pydantic #12731 | `tests/test_docs.py::test_docs_examples[docs/concepts/unions.md:413-468]` | O | The change to the Rust validator `TaggedUnionValidator` (`pydantic-core/src/validators/union.rs`) makes the error's location hold the name of the selected member, from `validator.get_name()`. The example of `unions.md` expects `pet.cat.black.black_name` and gets `pet.tagged-union[BlackCat,WhiteCat].BlackCat.black_name`. |
| 31 | pydantic #12731 | `tests/test_docs.py::test_docs_examples[docs/concepts/unions.md:497-589]` | O | The change to the Rust validator `TaggedUnionValidator` (`pydantic-core/src/validators/union.rs`) makes the error's location hold the name of the selected member, from `validator.get_name()`. The recursive example of `unions.md` expects `x.model.x.model.x` and gets `x.DiscriminatedModel.x.DiscriminatedModel.x`. |
| 32 | pydantic #12731 | `tests/test_docs.py::test_docstrings_examples[pydantic/types.py:3196-3221]` | O | The change to the Rust validator `TaggedUnionValidator` (`pydantic-core/src/validators/union.rs`) makes the error's location hold the name of the selected member, from `validator.get_name()`. The example of `pydantic/types.py` expects `j.dict.a.dict.b`, and the printed message names both members as `dict[str,...]`. |
| 33 | pydantic #12731 | `tests/test_types.py::test_json_value` | O | The change to the Rust validator `TaggedUnionValidator` (`pydantic-core/src/validators/union.rs`) makes the error's location hold the name of the selected member, from `validator.get_name()`. Validating the nested JSON value, both `'dict'` parts of the expected location appear as `'dict[str,...]'` in the error. |
| 34 | pydantic #12731 | `tests/test_validate_call.py::test_annotated_discriminator` | O | The change to the Rust validator `TaggedUnionValidator` (`pydantic-core/src/validators/union.rs`) makes the error's location hold the name of the selected member, from `validator.get_name()`. Validating argument 0, the required field's location is `(0, 'Dog', 'bark')`, and the test expects `(0, 'dog', 'bark')`. |
| 35 | pydantic #12831 | `tests/test_docs.py::test_docs_examples[docs/concepts/unions.md:497-589]` | O | The example uses a union with a callable discriminator. The change to the native `TaggedUnionValidator` of `pydantic-core/src/validators/union.rs` passes `use_tag_as_loc=false`, so it no longer adds each member's tag to the error. The example still expects `x.model.x.model.x` and now prints `x.x.x`. |
| 36 | pydantic #12831 | `tests/test_docs.py::test_docstrings_examples[pydantic/types.py:3194-3219]` | O | The example uses a union with a callable discriminator. The change to the native `TaggedUnionValidator` of `pydantic-core/src/validators/union.rs` passes `use_tag_as_loc=false`, so it no longer adds each member's tag to the error. The example still expects `j.dict.a.dict.b` and now prints `j.a.b`. |
| 37 | pydantic #12840 | `tests/test_exports.py::test_public_internal` | C | While the test runs, `Path.glob` lists `pydantic/*.py`. The pattern finds `pydantic/models.py`, a Python module added after M. `exec_module` runs its first line, `class ElegantClass(BaseModel)`, and fails with a `NameError` because `BaseModel` is not defined. The pattern also takes in the new `pydantic/pydantic.py`, but the traceback attests the failure in `models.py` alone. |
| 38 | pydantic #12873 | `tests/test_deprecated.py::test_json_schema` | C | The test calls `m.schema()` on `SimpleModel`. When `pydantic-core/python/pydantic_core/core_schema.py` is imported, the change adds `'return-as-is'` to `CoreSchemaType`, out of the reach of the coverage at M. `GenerateJsonSchema` goes through that list when it initializes and raises a `TypeError` looking for the nonexistent method `return_as_is_schema`. |
| 39 | pydantic #12873 | `tests/test_json_schema.py::test_chain_schema` | C | The test calls `GenerateJsonSchema()` for the chain schema. When `pydantic-core/python/pydantic_core/core_schema.py` is imported, the change adds `'return-as-is'` to `CoreSchemaType`, out of the reach of the coverage at M. `GenerateJsonSchema` goes through that list when it initializes and raises a `TypeError` looking for the nonexistent method `return_as_is_schema`. |
| 40 | pydantic #12873 | `tests/test_json_schema.py::test_deprecated_classes_json_schema[BaseModel]` | C | The test calls `TypeAdapter(cls).json_schema()` for the model `MyModel`. When `pydantic-core/python/pydantic_core/core_schema.py` is imported, the change adds `'return-as-is'` to `CoreSchemaType`, out of the reach of the coverage at M. `GenerateJsonSchema` goes through that list when it initializes and raises a `TypeError` looking for the nonexistent method `return_as_is_schema`. |
| 41 | pydantic #12873 | `tests/test_json_schema.py::test_deprecated_classes_json_schema[pydantic-dataclass]` | C | The test calls `TypeAdapter(cls).json_schema()` for `MyPydanticDataclass`. When `pydantic-core/python/pydantic_core/core_schema.py` is imported, the change adds `'return-as-is'` to `CoreSchemaType`, out of the reach of the coverage at M. `GenerateJsonSchema` goes through that list when it initializes and raises a `TypeError` looking for the nonexistent method `return_as_is_schema`. |
| 42 | pydantic #12873 | `tests/test_json_schema.py::test_json_schema_arguments_v3_aliases` | C | The test calls `GenerateJsonSchema()` for an arguments schema with aliases. When `pydantic-core/python/pydantic_core/core_schema.py` is imported, the change adds `'return-as-is'` to `CoreSchemaType`, out of the reach of the coverage at M. `GenerateJsonSchema` goes through that list when it initializes and raises a `TypeError` looking for the nonexistent method `return_as_is_schema`. |
| 43 | pydantic #12873 | `tests/test_json_schema.py::test_json_schema_arguments_v3_var_kwargs_unpacked_typed_dict_not_required` | C | The test calls `GenerateJsonSchema()` for the `TypedDict` argument with the optional key `a`. When `pydantic-core/python/pydantic_core/core_schema.py` is imported, the change adds `'return-as-is'` to `CoreSchemaType`, out of the reach of the coverage at M. `GenerateJsonSchema` goes through that list when it initializes and raises a `TypeError` looking for the nonexistent method `return_as_is_schema`. |
| 44 | pydantic #12873 | `tests/test_json_schema.py::test_json_schema_arguments_v3_var_kwargs_unpacked_typed_dict_required` | C | The test calls `GenerateJsonSchema()` for the `TypedDict` argument with the required key `a`. When `pydantic-core/python/pydantic_core/core_schema.py` is imported, the change adds `'return-as-is'` to `CoreSchemaType`, out of the reach of the coverage at M. `GenerateJsonSchema` goes through that list when it initializes and raises a `TypeError` looking for the nonexistent method `return_as_is_schema`. |
| 45 | pydantic #12873 | `tests/test_json_schema.py::test_schema_no_definitions` | C | The test calls `models_json_schema([])` for the schema with no definitions. When `pydantic-core/python/pydantic_core/core_schema.py` is imported, the change adds `'return-as-is'` to `CoreSchemaType`, out of the reach of the coverage at M. `GenerateJsonSchema` goes through that list when it initializes and raises a `TypeError` looking for the nonexistent method `return_as_is_schema`. |
| 46 | pydantic #12873 | `tests/test_json_schema.py::test_union_format_primitive_type_array_deduplicated` | C | The test calls `GenerateJsonSchema(union_format='primitive_type_array')`. When `pydantic-core/python/pydantic_core/core_schema.py` is imported, the change adds `'return-as-is'` to `CoreSchemaType`, out of the reach of the coverage at M. `GenerateJsonSchema` goes through that list when it initializes and raises a `TypeError` looking for the nonexistent method `return_as_is_schema`. |
| 47 | pydantic #12873 | `tests/test_type_adapter.py::test_core_schema_respects_defer_build[schema-DataClassModel-config4]` | C | The test calls `type_adapter.json_schema()` for `DataClassModel` with `defer_build=False`. When `pydantic-core/python/pydantic_core/core_schema.py` is imported, the change adds `'return-as-is'` to `CoreSchemaType`, out of the reach of the coverage at M. `GenerateJsonSchema` goes through that list when it initializes and raises a `TypeError` looking for the nonexistent method `return_as_is_schema`. |
| 48 | pydantic #12873 | `tests/test_type_adapter.py::test_core_schema_respects_defer_build[schema-DynamicModel-config2]` | C | The test calls `type_adapter.json_schema()` for `DynamicModel` with `defer_build=False`. When `pydantic-core/python/pydantic_core/core_schema.py` is imported, the change adds `'return-as-is'` to `CoreSchemaType`, out of the reach of the coverage at M. `GenerateJsonSchema` goes through that list when it initializes and raises a `TypeError` looking for the nonexistent method `return_as_is_schema`. |
| 49 | pydantic #12873 | `tests/test_type_adapter.py::test_core_schema_respects_defer_build[schema-Model-config0]` | C | The test calls `type_adapter.json_schema()` for `Model` with `defer_build=False`. When `pydantic-core/python/pydantic_core/core_schema.py` is imported, the change adds `'return-as-is'` to `CoreSchemaType`, out of the reach of the coverage at M. `GenerateJsonSchema` goes through that list when it initializes and raises a `TypeError` looking for the nonexistent method `return_as_is_schema`. |
| 50 | pydantic #12873 | `tests/test_types_typeddict.py::test_typeddict_core_schema_no_cls_extra_config` | C | The test calls `GenerateJsonSchema()` for the `TypedDict`'s `cs_forbid` schema. When `pydantic-core/python/pydantic_core/core_schema.py` is imported, the change adds `'return-as-is'` to `CoreSchemaType`, out of the reach of the coverage at M. `GenerateJsonSchema` goes through that list when it initializes and raises a `TypeError` looking for the nonexistent method `return_as_is_schema`. |
| 51 | pydantic #12944 | `tests/test_serialize.py::test_serialize_extra_allow_subclass_1` | O | Serializing `Child` as `Parent`, the native `ModelSerializer` of `model.rs` passes `__pydantic_extra__` to the serializer of `fields.rs`. So `model_dump()` includes the extra field `y=2` beside `x=1` inside `inner`, although `Parent`'s declared schema has only `x`. |
| 52 | pydantic #13344 | `tests/test_serialize.py::test_subclass_support_unions_with_forward_ref` | O | `Foo.items` takes `list[Foo]` or `list[Bar]`. The change to the Rust serializer of lists (`list.rs`) applies `SerCheck::None` to each item. Dumping the two `Baz` objects, `model_dump()` gives two empty dicts where `bar_id=1` and `bar_id=3` were expected. |
| 53 | pydantic #13344 | `tests/test_types.py::test_union_compound_types` | O | The Rust serializer of dicts (`dict.rs`) applies `SerCheck::None` to each value. Serializing the field `values`, a union that takes `dict[str, str]` and `dict[str, list[str]]`, `model_dump()` emits a warning because it expected `str` and got `['pika']`. |
| 54 | pydantic #13345 | `tests/benchmarks/test_model_serialization.py::test_complex_model_serialization` | O | In the benchmark, `model_dump()` calls `to_python` and emits a warning on `field2`, since it finds `2.2` where it expected `int`. The change is in pydantic-core's Rust serializers. Those of collections assign `SerCheck::None` to each item, and `union.rs` checks `in_collection` when it chooses how to try the members. |
| 55 | pydantic #13345 | `tests/benchmarks/test_model_serialization.py::test_model_json_serialization` | O | In the benchmark, `model_dump_json()` calls `to_json` and emits a warning on `field2`, since it finds `2.2` where it expected `int`. The change is in pydantic-core's Rust serializers. Those of collections assign `SerCheck::None` to each item, and `union.rs` checks `in_collection` when it chooses how to try the members. |
| 56 | pydantic #13345 | `tests/test_root_model.py::test_root_model_dump_with_base_model[BR]` | O | With the order `BModel \| RModel`, `model_dump()` turns the first two values, `RModel(1)` and `RModel(2)`, into empty dicts. The test expected the integers `1` and `2`. The change is in pydantic-core's Rust serializers. Those of collections assign `SerCheck::None` to each item, and `union.rs` checks `in_collection` when it chooses how to try the members. |
| 57 | pydantic #13345 | `tests/test_root_model.py::test_root_model_dump_with_base_model[RB]` | O | With the order `RModel \| BModel`, `model_dump()` emits a warning on the field `root` when it finds `BModel(value='abc')` where it expected `RModel`. The change is in pydantic-core's Rust serializers. Those of collections assign `SerCheck::None` to each item, and `union.rs` checks `in_collection` when it chooses how to try the members. |
| 58 | pydantic #13345 | `tests/test_serialize.py::test_subclass_support_unions_with_forward_ref` | O | Dumping `Foo.items`, the union `list[Foo] \| list[Bar]` gives two empty dicts for the `Baz` instances. `bar_id=1` and `bar_id=3` were expected. The change is in pydantic-core's Rust serializers. Those of collections assign `SerCheck::None` to each item, and `union.rs` checks `in_collection` when it chooses how to try the members. |
| 59 | pydantic #13345 | `tests/test_types.py::test_union_compound_types` | O | Dumping the field `values`, `model_dump()` emits a warning because the serializer expects `str` and gets `['pika']` as the dict's value. The change is in pydantic-core's Rust serializers. Those of collections assign `SerCheck::None` to each item, and `union.rs` checks `in_collection` when it chooses how to try the members. |
| 60 | pydantic #13346 | `tests/benchmarks/test_model_serialization.py::test_complex_model_serialization` | O | In the benchmark, `model_dump()` calls `to_python` and emits a warning on `field2`, since it finds `2.2` where it expected `int`. The change is in pydantic-core's Rust serializers. Those of collections assign `SerCheck::None` to each item, and `union.rs` checks `in_collection` when it chooses how to try the members. |
| 61 | pydantic #13346 | `tests/benchmarks/test_model_serialization.py::test_model_json_serialization` | O | In the benchmark, `model_dump_json()` calls `to_json` and emits a warning on `field2`, since it finds `2.2` where it expected `int`. The change is in pydantic-core's Rust serializers. Those of collections assign `SerCheck::None` to each item, and `union.rs` checks `in_collection` when it chooses how to try the members. |
| 62 | pydantic #13346 | `tests/test_root_model.py::test_root_model_dump_with_base_model[BR]` | O | With the order `BModel \| RModel`, `model_dump()` turns the first two values, `RModel(1)` and `RModel(2)`, into empty dicts. The test expected the integers `1` and `2`. The change is in pydantic-core's Rust serializers. Those of collections assign `SerCheck::None` to each item, and `union.rs` checks `in_collection` when it chooses how to try the members. |
| 63 | pydantic #13346 | `tests/test_root_model.py::test_root_model_dump_with_base_model[RB]` | O | With the order `RModel \| BModel`, `model_dump()` emits a warning on the field `root` when it finds `BModel(value='abc')` where it expected `RModel`. The change is in pydantic-core's Rust serializers. Those of collections assign `SerCheck::None` to each item, and `union.rs` checks `in_collection` when it chooses how to try the members. |
| 64 | pydantic #13346 | `tests/test_serialize.py::test_subclass_support_unions_with_forward_ref` | O | Dumping `Foo.items`, the union `list[Foo] \| list[Bar]` gives two empty dicts for the `Baz` instances. `bar_id=1` and `bar_id=3` were expected. The change is in pydantic-core's Rust serializers. Those of collections assign `SerCheck::None` to each item, and `union.rs` checks `in_collection` when it chooses how to try the members. |
| 65 | pydantic #13346 | `tests/test_types.py::test_union_compound_types` | O | Dumping the field `values`, `model_dump()` emits a warning because the serializer expects `str` and gets `['pika']` as the dict's value. The change is in pydantic-core's Rust serializers. Those of collections assign `SerCheck::None` to each item, and `union.rs` checks `in_collection` when it chooses how to try the members. |
| 66 | pydantic #13502 | `tests/test_docs.py::test_docstrings_examples[pydantic/functional_serializers.py:96-144]` | O | The example of `functional_serializers.py` calls `handler(value, info)` from `convert_to_utc`. The change to `SerializationCallable.__call__`, in the Rust module `function.rs`, takes that second argument as `index_key` and rejects the object with a `TypeError`, which `model_dump()` passes on as a `PydanticSerializationError`. The message allows `int`, `str` or `None` as the key. |
| 67 | pydantic #13506 | `tests/test_docs.py::test_docstrings_examples[pydantic/functional_serializers.py:96-144]` | O | The example of `functional_serializers.py` calls `handler(value, info)` from `convert_to_utc`. The change to `SerializationCallable.__call__`, in the Rust module `function.rs`, takes that second argument as `index_key` and rejects the object with a `TypeError`, which `model_dump()` passes on as a `PydanticSerializationError`. The message names `SerializationInfo` as the object received and asks for an integer or a string. |
| 68 | mitmproxy #8424 | `test/mitmproxy/tools/web/test_app.py::test_generated_files[filename4]` | C | The glob `web/gen/*.py` makes the parameters at collection. At H, `filename4` is the new Python module `web/gen/status_codes.py`, which M lacks. On import, Python finds an unterminated string on line 18 and raises a `SyntaxError` before `make()` runs or the generated file is read. What was recorded at M does not show which file held that position. |
| 69 | electricitymaps-contrib #8515 | `electricitymap/contrib/parsers/tests/test_JP_KN.py::test_snapshot_get_image_text_on_real_kepco_gifs` | N | Processing the test GIFs, `JP_KN.get_image_text` calls `pytesseract.image_to_string`. The subprocess fails because the `tesseract` executable is not available. The same `FileNotFoundError` shows at M, at H and in the rerun. The GIFs and JP_KN's snapshot did not change. |
| 70 | electricitymaps-contrib #8515 | `electricitymap/contrib/parsers/tests/test_JP_KN.py::test_snapshot_reactor_rows_capacity_and_operation_percentage` | N | After reading `live_unten.html`, `extract_operation_percentage` calls `get_image_text` to get the percentage by OCR. The `tesseract` executable is missing, and the same `FileNotFoundError` comes at M, at H and in the rerun. This test's HTML, images and snapshot stayed the same. |

## The share, and what section 13.2 can conclude

D-021: for k file dependencies among n, the share is marginal when the
one-sided 95% Clopper-Pearson upper bound of k out of n is below 10%, not
marginal when 1 minus the upper bound of n - k out of n is above 10%, and
undecided otherwise. By `clopper_pearson_upper` (FACT, 2026-11-27):

| Failed tests left out | Marginal with | Not marginal with |
|---|---|---|
| Slice 3's 70 | at most 2 F | 12 F or more |
| those and the window's 14, which hold no F (D-023), 84 | at most 3 F | 14 F or more |

Between, the share is undecided. As D-021 says of the window's, these are not
independent draws: #13346's 6 are #13345's, 9 of #12731's 21 are
parametrizations of one test, and other node ids recur across records, so the
bound is narrower than they warrant. On 2026-11-28, before any of the 70 was
classified, the user chose the second count, the 84 (D-032).

On 2026-12-08 the user classified the 70 (D-042). By D-021's rule, with the
report's `clopper_pearson_upper`:

| Cause | Slice 3's 70 | The 84, with the window's 14 |
|---|---|---|
| F, a file dependency | 0 | 0 |
| C, Python code that the coverage at M does not measure | 16: #4801's 1, #12840's 1, #12873's 13 and #8424's 1 | 19, with #5097's 3 |
| N, a cause other than the change | 2, #8515's | 5, with D-017's 3 |
| O, any other cause | 52: #5200's 2, #12294's 10, #12731's 21, #12831's 2, #12944's 1, #13344's 2, #13345's 6, #13346's 6, #13502's 1 and #13506's 1 | 60, with #4962's and #5050's 8 |
| All | 70 | 84 |

- The share of file dependencies is 0 out of 84. Its one-sided 95% upper
  bound is 3.5%, below 10%, so by D-021 the share is marginal. Its lower
  bound, 1 minus the upper bound of 84 out of 84, is 0%.
- By D-036, file tracing is left unbuilt, and the product stays pure coverage
  with its floor.
- By D-041, the fifth bet is F, the shadow on a project's own CI, if the user
  finds such a project; if not, D, a column for test code, since the 84 hold
  19 C, 4 or more, with E fixed before its first record. By D-021's rule
  applied to C, 19 out of 84 is not marginal: its upper bound is 31.4% and
  its lower bound 15.3%.
- As said above, the 84 are not independent draws, so the bound is narrower
  than they warrant.

## Where each fact comes from

- The records: verdict, head, merge-base, M, the tests left out with their
  pairs, node ids and rows, the paths with no column and import-only.
- The CSVs: each run's id, start and the CI job's outcome.
- The clones: the commits from the merge-base to H, `git log`; the changed
  paths, `git diff --numstat --no-renames` from the merge-base to H; and the
  tests' code at H, `git show`.
- The work directory: each test's outcome and message in `junit.xml`,
  `rerun.xml` and `junit-m.xml`.
- The paths from each change to its failure, 2026-12-03: the clones at each
  record's H and M, with `git show`, `git grep`, `git diff`, `git log` and
  `git ls-tree`; the failures' tracebacks in `junit.xml`, and the outcome
  counts of `junit.xml` and `rerun.xml`; the report's rows; the records'
  `no_column` and `import_only`; and `pilots/mitmproxy.toml` and
  `pilots/pydantic.toml`.
- The bounds: `clopper_pearson_upper` of `src/distiller/report.py`.
