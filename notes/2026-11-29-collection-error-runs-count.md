# Slice 3's runs rejected for collection errors: the failed tests beside them, 2026-11-29

Note 112 of `TASKS.md`: under pytest-xdist, a full run with collection errors
runs the tests that it could collect too, and the tool rejects such a run with
`collection-error` whatever else its JUnit holds, so a failed test there counts
in no figure. Of the 64 runs that Slice 3's replay rejected for
`collection-error`, `2026-11-28-rejected-junit-check.md` read the full-run JUnit
of 15, and found failed tests beside the collection errors in one of them,
zha-device-handlers' #5685, 10 of them. How many of the other 49 hold failed
tests beside their collection errors was not counted; this note counts it. As
the user approved on 2026-11-29, the rule below was written, and committed,
before any of those 49 runs' files was read.

Labels: **FACT**; **INFERENCE**; **OPINION**, the agent's view.

## The runs

The 64 records of Slice 3's nine record files, as copied in
`2026-11-27-slice-3-records-<project>.jsonl`, whose `verdict` is `rejected`,
with `"reason":"collection-error"` and `"input":"junit"` (FACT, counted on
2026-11-29 from the records alone, which hold no test):

| Pilot | Runs | Of them, read by `2026-11-28-rejected-junit-check.md` |
|---|---|---|
| chonkie | 4 | 0 |
| click | 5 | 0 |
| electricitymaps-contrib | 2 | 1, #8897 |
| pydantic | 8 | 1, #14189 |
| rally | 1 | 0 |
| zha-device-handlers | 44 | 13 |
| All | 64 | 15 |

mitmproxy, pydantic-settings and verifiers have none. So the other 49 are
chonkie's 4, click's 5, electricitymaps-contrib's 1, pydantic's 7, rally's 1
and zha-device-handlers' 31.

## The rule

Written before any of the 49 runs' JUnit files, rerun files or log entries was
read (FACT, this note's first commit).

Where each run's files are:

- They are the files that the `inputs` of its pull request's `tool` step name
  in the pilot's log, `~/code/distiller-replay/slice-3/<project>.log`:
  `junit_file`, the full run's JUnit, and `rerun_file`, the rerun file, or
  none. Of the log, only those `inputs` are used.
- The full run's JUnit counts only if its SHA-256 is the record's
  `junit_sha256`. A run whose files are missing, or whose JUnit differs, is
  listed as not counted, with why.
- Both files are parsed with defusedxml, as the tool parses them. Nothing is
  run: no suite and no tool. The count is made by a script that only reads,
  and the note says where it is.

What is counted in each run, by the SPEC's definitions:

- Its collection errors: the test cases with an empty `classname` and an
  `error` whose message is `collection failure`, each module once, by its
  `name`, since a run under pytest-xdist may give one more than once.
- pytest's internal error, `classname="pytest"` and `name="internal"`, is not a
  test: it is listed if a file holds it. So is a test case that lacks a
  `classname` or a `name`, which is not counted.
- Its tests beside the collection errors: every other test case, each test
  once, by its pair (`classname`, `name`).
- Its failed tests beside them: the tests with at least one test case that has
  a `failure` or an `error`.
- Of those, the ones that the rerun file discards: the tests that it holds and
  whose test cases there have no `failure`, no `error` and no `skipped`, the
  only pass that discards a failure. With no rerun file, or with one that
  defusedxml cannot parse, which is listed, none is discarded. The others
  stand.

Each run is then in one class:

- **no failure beside**: no failed test beside its collection errors;
- **all discarded**: failed tests beside them, and the rerun file discards
  every one;
- **red beside**: at least one failed test beside them stands. With its
  collection errors set apart, such a run would be red by the SPEC's
  definition.

The note gives, for each run, its pilot, pull request, collection errors, tests
beside them, failed tests, discarded and standing, and its class; for each run
red beside, its standing failed tests by pair, grouped by `classname`; and the
totals for each pilot and for the 49, each failed test counted once for each
record, as D-021 counts the failed tests left out. Failures inherited from M
are not set apart, as they are not in evaluated runs.

The script runs first on the 15 runs that `2026-11-28-rejected-junit-check.md`
read, and its results there must be that note's: 759 collection errors, in each
run as many as that note's table gives modules; at #5685, 10 failed tests beside
them, all in `tests/test_tuya_spm01v2.py`, so with a `classname` that is
`tests.test_tuya_spm01v2` or starts with `tests.test_tuya_spm01v2.`; and no
failed test beside them in the other 14. If they are not, nothing of the 49 is
read, and the difference goes to the user.

What the count does not tell: whether the selection would have held a failed
test, since the tool evaluates no rejected run and this check runs none; and
whether a failure comes from the pull request's own change. It changes no
record and no figure: the Next bet's bound stays 5.5%, 10 missed pull requests
out of 306 with a red run, and whether a later slice evaluates such runs stays
the user's to decide (note 112).

## The count

Read on 2026-11-29, after the rule's commit, 64c5a6d, by
`count_collection_error_runs.py`, beside this note (FACT, unless labeled).

### The 15, checked first

The script's results on the 15 are those of
`2026-11-28-rejected-junit-check.md`, with no difference: 759 collection errors,
in each run as many as that note's table gives modules; at #5685, 10 failed
tests beside them, all in `tests/test_tuya_spm01v2.py`, none of them discarded
by its rerun file; and no failed test beside them in the other 14. It also gives
that note's tests beside the collection errors, 19 at #5456 and five others and
4,811 at #5548. So the 49 were read.

| Pilot | Pull request | Collection errors | Tests beside | Failed | Discarded | Standing | Rerun file | Class |
|---|---|---|---|---|---|---|---|---|
| electricitymaps-contrib | #8897 | 89 | 0 | 0 | 0 | 0 | none | no failure beside |
| pydantic | #14189 | 1 | 3 | 0 | 0 | 0 | none | no failure beside |
| zha-device-handlers | #5201 | 52 | 74 | 0 | 0 | 0 | none | no failure beside |
| zha-device-handlers | #5273 | 55 | 19 | 0 | 0 | 0 | none | no failure beside |
| zha-device-handlers | #5293 | 57 | 159 | 0 | 0 | 0 | none | no failure beside |
| zha-device-handlers | #5324 | 51 | 73 | 0 | 0 | 0 | none | no failure beside |
| zha-device-handlers | #5410 | 54 | 19 | 0 | 0 | 0 | none | no failure beside |
| zha-device-handlers | #5456 | 54 | 19 | 0 | 0 | 0 | none | no failure beside |
| zha-device-handlers | #5480 | 54 | 19 | 0 | 0 | 0 | none | no failure beside |
| zha-device-handlers | #5482 | 54 | 19 | 0 | 0 | 0 | none | no failure beside |
| zha-device-handlers | #5483 | 54 | 19 | 0 | 0 | 0 | none | no failure beside |
| zha-device-handlers | #5548 | 1 | 4,811 | 0 | 0 | 0 | none | no failure beside |
| zha-device-handlers | #5685 | 57 | 169 | 10 | 0 | 10 | read | red beside |
| zha-device-handlers | #5734 | 63 | 32 | 0 | 0 | 0 | none | no failure beside |
| zha-device-handlers | #5760 | 63 | 32 | 0 | 0 | 0 | none | no failure beside |

### The 49

All 49 were counted: in each, a `tool` step of the pilot's log names a JUnit
file with the record's SHA-256; no file holds pytest's internal error or a test
case with no `classname` or `name`; and the rerun file of each run that has one
was parsed.

| Pilot | Pull request | Collection errors | Tests beside | Failed | Discarded | Standing | Rerun file | Class |
|---|---|---|---|---|---|---|---|---|
| chonkie | #439 | 1 | 898 | 0 | 0 | 0 | none | no failure beside |
| chonkie | #456 | 54 | 223 | 41 | 0 | 41 | read | red beside |
| chonkie | #510 | 60 | 286 | 44 | 0 | 44 | read | red beside |
| chonkie | #593 | 31 | 920 | 71 | 0 | 71 | read | red beside |
| click | #3599 | 1 | 0 | 0 | 0 | 0 | none | no failure beside |
| click | #3690 | 2 | 0 | 0 | 0 | 0 | none | no failure beside |
| click | #3717 | 1 | 0 | 0 | 0 | 0 | none | no failure beside |
| click | #3719 | 1 | 0 | 0 | 0 | 0 | none | no failure beside |
| click | #3742 | 1 | 0 | 0 | 0 | 0 | none | no failure beside |
| electricitymaps-contrib | #8660 | 3 | 0 | 0 | 0 | 0 | none | no failure beside |
| pydantic | #12760 | 1 | 0 | 0 | 0 | 0 | none | no failure beside |
| pydantic | #13010 | 1 | 0 | 0 | 0 | 0 | none | no failure beside |
| pydantic | #13110 | 17 | 0 | 0 | 0 | 0 | none | no failure beside |
| pydantic | #13205 | 1 | 0 | 0 | 0 | 0 | none | no failure beside |
| pydantic | #13598 | 87 | 0 | 0 | 0 | 0 | none | no failure beside |
| pydantic | #13662 | 2 | 0 | 0 | 0 | 0 | none | no failure beside |
| pydantic | #13723 | 26 | 0 | 0 | 0 | 0 | none | no failure beside |
| rally | #2069 | 52 | 0 | 0 | 0 | 0 | none | no failure beside |
| zha-device-handlers | #3986 | 43 | 4 | 0 | 0 | 0 | none | no failure beside |
| zha-device-handlers | #4303 | 50 | 71 | 0 | 0 | 0 | none | no failure beside |
| zha-device-handlers | #4352 | 43 | 19 | 0 | 0 | 0 | none | no failure beside |
| zha-device-handlers | #4488 | 45 | 19 | 0 | 0 | 0 | none | no failure beside |
| zha-device-handlers | #4499 | 41 | 17 | 1 | 0 | 1 | read | red beside |
| zha-device-handlers | #4520 | 51 | 73 | 0 | 0 | 0 | none | no failure beside |
| zha-device-handlers | #4599 | 50 | 73 | 0 | 0 | 0 | none | no failure beside |
| zha-device-handlers | #4622 | 41 | 20 | 0 | 0 | 0 | none | no failure beside |
| zha-device-handlers | #4624 | 1 | 4,583 | 0 | 0 | 0 | none | no failure beside |
| zha-device-handlers | #4632 | 41 | 63 | 0 | 0 | 0 | none | no failure beside |
| zha-device-handlers | #4701 | 41 | 20 | 0 | 0 | 0 | none | no failure beside |
| zha-device-handlers | #4705 | 41 | 20 | 0 | 0 | 0 | none | no failure beside |
| zha-device-handlers | #4714 | 41 | 20 | 0 | 0 | 0 | none | no failure beside |
| zha-device-handlers | #4716 | 41 | 20 | 0 | 0 | 0 | none | no failure beside |
| zha-device-handlers | #4735 | 41 | 20 | 0 | 0 | 0 | none | no failure beside |
| zha-device-handlers | #4744 | 41 | 20 | 0 | 0 | 0 | none | no failure beside |
| zha-device-handlers | #4792 | 43 | 19 | 0 | 0 | 0 | none | no failure beside |
| zha-device-handlers | #4825 | 44 | 19 | 0 | 0 | 0 | none | no failure beside |
| zha-device-handlers | #4836 | 44 | 19 | 0 | 0 | 0 | none | no failure beside |
| zha-device-handlers | #4852 | 45 | 19 | 0 | 0 | 0 | none | no failure beside |
| zha-device-handlers | #4950 | 46 | 19 | 0 | 0 | 0 | none | no failure beside |
| zha-device-handlers | #4976 | 46 | 19 | 0 | 0 | 0 | none | no failure beside |
| zha-device-handlers | #5016 | 1 | 4,761 | 0 | 0 | 0 | none | no failure beside |
| zha-device-handlers | #5023 | 47 | 19 | 0 | 0 | 0 | none | no failure beside |
| zha-device-handlers | #5057 | 46 | 19 | 0 | 0 | 0 | none | no failure beside |
| zha-device-handlers | #5143 | 52 | 19 | 0 | 0 | 0 | none | no failure beside |
| zha-device-handlers | #5172 | 1 | 4,827 | 0 | 0 | 0 | none | no failure beside |
| zha-device-handlers | #5186 | 51 | 73 | 0 | 0 | 0 | none | no failure beside |
| zha-device-handlers | #5187 | 50 | 73 | 0 | 0 | 0 | none | no failure beside |
| zha-device-handlers | #5214 | 50 | 73 | 0 | 0 | 0 | none | no failure beside |
| zha-device-handlers | #5262 | 51 | 73 | 0 | 0 | 0 | none | no failure beside |

| Pilot | Runs | No failure beside | All discarded | Red beside | Failed | Discarded | Standing |
|---|---|---|---|---|---|---|---|
| chonkie | 4 | 1 | 0 | 3 | 156 | 0 | 156 |
| click | 5 | 5 | 0 | 0 | 0 | 0 | 0 |
| electricitymaps-contrib | 1 | 1 | 0 | 0 | 0 | 0 | 0 |
| pydantic | 7 | 7 | 0 | 0 | 0 | 0 | 0 |
| rally | 1 | 1 | 0 | 0 | 0 | 0 | 0 |
| zha-device-handlers | 31 | 30 | 0 | 1 | 1 | 0 | 1 |
| The 49 | 49 | 45 | 0 | 4 | 157 | 0 | 157 |
| The 64, with the 15 | 64 | 59 | 0 | 5 | 167 | 0 | 167 |

### The standing failed tests of the five runs red beside

Grouped by `classname`, with the number of tests in each group; #5685's are the
10 of `2026-11-28-rejected-junit-check.md`.

- chonkie's #456, 41:
  - `tests.test_pipeline.TestPipelineBasics` (3): `test_pipeline_requires_input`, `test_pipeline_with_direct_text_input`, `test_pipeline_with_multiple_texts`
  - `tests.test_pipeline.TestPipelineChaining` (2): `test_complex_chaining`, `test_fluent_api_returns_pipeline`
  - `tests.test_pipeline.TestPipelineChef` (3): `test_pipeline_with_multiple_chefs_raises_error`, `test_pipeline_with_text_chef`, `test_pipeline_without_chef`
  - `tests.test_pipeline.TestPipelineChunkers` (3): `test_pipeline_with_recursive_chunker`, `test_pipeline_with_sentence_chunker`, `test_pipeline_with_token_chunker`
  - `tests.test_pipeline.TestPipelineComponentCaching` (2): `test_component_reuse_across_runs`, `test_different_parameters_create_new_instances`
  - `tests.test_pipeline.TestPipelineEdgeCases` (4): `test_empty_text_input`, `test_very_long_text`, `test_very_short_text`, `test_whitespace_only_text`
  - `tests.test_pipeline.TestPipelineErrorHandling` (2): `test_file_not_found_error`, `test_invalid_parameters_raise_error`
  - `tests.test_pipeline.TestPipelineFetcher` (3): `test_pipeline_with_directory`, `test_pipeline_with_extension_filter`, `test_pipeline_with_single_file`
  - `tests.test_pipeline.TestPipelineIntegration` (3): `test_batch_text_processing`, `test_complete_pipeline_with_text_input`, `test_pipeline_preserves_document_structure`
  - `tests.test_pipeline.TestPipelineRefineries` (2): `test_pipeline_with_multiple_refineries`, `test_pipeline_with_overlap_refinery`
  - `tests.test_pipeline.TestPipelineReturnTypes` (3): `test_directory_fetch_returns_list`, `test_multiple_texts_returns_list`, `test_single_text_returns_document`
  - `tests.test_pipeline.TestPipelineStepOrdering` (2): `test_pipeline_refinery_after_chunker`, `test_pipeline_reorders_steps`
  - `tests.test_pipeline.TestPipelineValidation` (2): `test_validation_multiple_chefs_error`, `test_validation_no_fetcher_no_text_error`
  - `tests.test_pipeline.TestPipelineWithFile` (3): `test_pipeline_directory_to_chunks`, `test_pipeline_directory_with_extension_filter`, `test_pipeline_single_file_to_chunks`
  - `tests.test_viz.TestVisualizerSaveMethod` (3): `test_save_empty_chunks`, `test_save_favicon_encoding_error`, `test_save_with_full_text`
  - `tests.test_viz.TestVisualizerThemeManagement` (1): `test_darken_color_invalid_hex`
- chonkie's #510, 44:
  - `tests.test_async_pipeline.TestPipelineAsync` (6): `test_pipeline_async_chaining`, `test_pipeline_async_concurrency`, `test_pipeline_async_directory_input`, `test_pipeline_async_file_input`, `test_pipeline_async_with_direct_text_input`, `test_pipeline_async_with_multiple_texts`
  - `tests.test_pipeline.TestPipelineBasics` (3): `test_pipeline_requires_input`, `test_pipeline_with_direct_text_input`, `test_pipeline_with_multiple_texts`
  - `tests.test_pipeline.TestPipelineChaining` (2): `test_complex_chaining`, `test_fluent_api_returns_pipeline`
  - `tests.test_pipeline.TestPipelineChef` (3): `test_pipeline_with_multiple_chefs_raises_error`, `test_pipeline_with_text_chef`, `test_pipeline_without_chef`
  - `tests.test_pipeline.TestPipelineChunkers` (3): `test_pipeline_with_recursive_chunker`, `test_pipeline_with_sentence_chunker`, `test_pipeline_with_token_chunker`
  - `tests.test_pipeline.TestPipelineComponentCaching` (2): `test_component_reuse_across_runs`, `test_different_parameters_create_new_instances`
  - `tests.test_pipeline.TestPipelineEdgeCases` (5): `test_empty_list_input`, `test_empty_text_input`, `test_very_long_text`, `test_very_short_text`, `test_whitespace_only_text`
  - `tests.test_pipeline.TestPipelineErrorHandling` (2): `test_file_not_found_error`, `test_invalid_parameters_raise_error`
  - `tests.test_pipeline.TestPipelineFetcher` (3): `test_pipeline_with_directory`, `test_pipeline_with_extension_filter`, `test_pipeline_with_single_file`
  - `tests.test_pipeline.TestPipelineIntegration` (3): `test_batch_text_processing`, `test_complete_pipeline_with_text_input`, `test_pipeline_preserves_document_structure`
  - `tests.test_pipeline.TestPipelineRefineries` (2): `test_pipeline_with_multiple_refineries`, `test_pipeline_with_overlap_refinery`
  - `tests.test_pipeline.TestPipelineReturnTypes` (3): `test_directory_fetch_returns_list`, `test_multiple_texts_returns_list`, `test_single_text_returns_document`
  - `tests.test_pipeline.TestPipelineStepOrdering` (2): `test_pipeline_refinery_after_chunker`, `test_pipeline_reorders_steps`
  - `tests.test_pipeline.TestPipelineValidation` (2): `test_validation_multiple_chefs_error`, `test_validation_no_fetcher_no_text_error`
  - `tests.test_pipeline.TestPipelineWithFile` (3): `test_pipeline_directory_to_chunks`, `test_pipeline_directory_with_extension_filter`, `test_pipeline_single_file_to_chunks`
- chonkie's #593, 71:
  - `tests.cloud.test_cloud_pipeline` (6): `test_pipeline_get_not_found`, `test_pipeline_get_success`, `test_pipeline_list_success`, `test_pipeline_run_requires_text_or_file`, `test_pipeline_run_with_text_mocks_save_and_execute`, `test_pipeline_validate_success`
  - `tests.handshakes.test_elastic_handshake` (3): `test_search_with_query`, `test_write_multiple_chunks`, `test_write_single_chunk`
  - `tests.handshakes.test_lancedb_handshake` (1): `test_lancedb_handshake_search_no_query_raises`
  - `tests.handshakes.test_milvus_handshake` (8): `test_milvus_handshake_init_creates_collection`, `test_milvus_handshake_init_uses_existing_collection`, `test_search_metadata_json_decode_error_is_ignored`, `test_search_requires_query_or_embedding`, `test_search_with_numpy_embedding`, `test_search_with_query`, `test_write_multiple_chunks`, `test_write_single_chunk_expands_to_list`
  - `tests.handshakes.test_mongodb_handshake` (8): `test_generate_document`, `test_generate_id`, `test_mongodb_handshake_init_defaults`, `test_mongodb_handshake_init_specific_db_collection`, `test_mongodb_handshake_search_with_embedding_vector`, `test_mongodb_handshake_search_with_query_orders_by_similarity`, `test_mongodb_handshake_write_multiple_chunks`, `test_mongodb_handshake_write_single_chunk`
  - `tests.handshakes.test_pgvector_handshake` (21): `test_pgvector_handshake_connection_priority`, `test_pgvector_handshake_create_index`, `test_pgvector_handshake_delete_collection`, `test_pgvector_handshake_dimension_detection_from_property`, `test_pgvector_handshake_dimension_detection_from_test_embedding`, `test_pgvector_handshake_dimension_detection_from_test_embedding_when_none`, `test_pgvector_handshake_generate_id`, `test_pgvector_handshake_generate_metadata`, `test_pgvector_handshake_generate_metadata_with_attributes`, `test_pgvector_handshake_get_collection_info`, `test_pgvector_handshake_init_custom_vector_dimensions`, `test_pgvector_handshake_init_with_connection_string`, `test_pgvector_handshake_init_with_existing_client`, `test_pgvector_handshake_init_with_individual_params`, `test_pgvector_handshake_is_available`, `test_pgvector_handshake_repr`, `test_pgvector_handshake_search`, `test_pgvector_handshake_search_with_filters`, `test_pgvector_handshake_search_without_metadata_and_similarity`, `test_pgvector_handshake_write_multiple_chunks`, `test_pgvector_handshake_write_single_chunk`
  - `tests.handshakes.test_turbopuffer_handshake` (4): `test_turbopuffer_handshake_write_and_search`, `test_turbopuffer_invalid_namespace_type_raises`, `test_turbopuffer_repr`, `test_turbopuffer_search_requires_query_or_embedding`
  - `tests.handshakes.test_weaviate_handshake` (16): `test_weaviate_handshake_batch_error_handling`, `test_weaviate_handshake_call`, `test_weaviate_handshake_close`, `test_weaviate_handshake_custom_connection_params`, `test_weaviate_handshake_delete_collection`, `test_weaviate_handshake_generate_id`, `test_weaviate_handshake_generate_properties`, `test_weaviate_handshake_generate_properties_with_optional_fields`, `test_weaviate_handshake_get_collection_info`, `test_weaviate_handshake_init_default`, `test_weaviate_handshake_init_specific_collection`, `test_weaviate_handshake_is_available`, `test_weaviate_handshake_repr`, `test_weaviate_handshake_write_multiple_chunks`, `test_weaviate_handshake_write_single_chunk`, `test_weaviate_handshake_write_upsert`
  - `tests.pipeline.test_pipeline_coverage.TestPipelineFromRecipe` (2): `test_from_recipe_empty_steps_raises`, `test_from_recipe_with_steps`
  - `tests.refinery.test_embedding_refinery` (2): `test_embeddings_refinery_initialization_with_string`, `test_embeddings_refinery_initialization_with_string_and_kwargs`
- zha-device-handlers' #4499, 1:
  - `tests.test_smartwings` (1): `test_smartwings_inverted_commands[WM25/L-Z]`
- zha-device-handlers' #5685, 10:
  - `tests.test_tuya_spm01v2` (10): `test_spm01v2_cluster`, `test_spm01v2_datapoints[\x009\x01\x02\x00\x04\x00\x02\x95\x84-energy-169348]`, `test_spm01v2_datapoints[\x00:\x02\x02\x00\x04\x00\x0009-produced_energy-12345]`, `test_spm01v2_datapoints[\x00<\x0f\x02\x00\x04\x00\x00\x00d-power_factor-100]`, `test_spm01v2_datapoints[\x00=e\x02\x00\x04\x00\x00\x13\x88-ac_frequency-5000]`, `test_spm01v2_datapoints[\x00Gf\x02\x00\x04\x00\x00\t%-voltage-2341]`, `test_spm01v2_datapoints[\x00Hg\x02\x00\x04\x00\x00\x00\x00-current-0]`, `test_spm01v2_datapoints[\x00Ih\x02\x00\x04\x00\x00\x00\x00-power-0]`, `test_spm01v2_multiple_datapoints`, `test_spm01v2_unknown_dp`

## What it says of note 112

- Of the 49, 4 runs hold failed tests beside their collection errors that their
  rerun files do not discard: chonkie's #456, #510 and #593, and
  zha-device-handlers' #4499, 157 failed tests, 156 of them chonkie's. With
  #5685, 5 of the 64 runs rejected for `collection-error` are red beside, with
  167 failed tests that count in no figure. No rerun file discarded any of them
  (FACT).
- Tests ran beside the collection errors only in chonkie's and
  zha-device-handlers' runs, whose configurations run pytest under pytest-xdist,
  with `-n logical` and `-n auto`. In the 14 runs of the 49 that are click's,
  electricitymaps-contrib's, pydantic's and rally's, the JUnit holds the
  collection errors alone, as the SPEC's prose says that pytest does by default
  (FACT). That pytest-xdist is why the others ran is an inference, from those
  configurations and from zha-device-handlers' CI log (INFERENCE).
- The 157 come in bundles, as D-032 says of the 84: 37 of #456's 41 are among
  #510's 44, all in `tests/test_pipeline.py`, and 61 of #593's 71 are in
  `tests/handshakes/` (FACT).
- Were the 5 runs red beside evaluated with their collection errors set apart,
  which the SPEC does not do, they would add 5 pull requests with a red run to
  the 306, and the Next bet's bound would be 5.4% if all five were caught, 10
  missed out of 311, and 7.3% if all five were missed, 15 out of 311: below its
  10% either way (by `clopper_pearson_upper`, 2026-11-29). Whether the selection
  would have held their failed tests, this count does not tell (FACT).
- No record and no figure changes: the Next bet's bound stays 5.5%, 10 missed
  pull requests out of 306 with a red run. Whether a later slice evaluates such
  runs, their collection errors set apart, or keeps rejecting them stays the
  user's to decide, with notes 107 to 109 (note 112).

## Where the evidence is

- `count_collection_error_runs.py`, beside this note, reads only: the records'
  copies beside this note, and the pilots' logs and the runs' JUnit and rerun
  files in the replay's work directory, `~/code/distiller-replay/slice-3/`. Run
  from the repository's root as its docstring says, `known` gives the first
  table above and `others` the second one and the totals (FACT, run on
  2026-11-29). Its two outputs, from which the tables and lists were written,
  are in the session's scratchpad, which may be gone.
