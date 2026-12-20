# DOI release policy

The main branch is the complete working archive. The `zenodo-release` branch is the curated snapshot intended for tagged GitHub releases and automatic Zenodo preservation.

For each new release:
1. Refresh the curated snapshot from the reviewed working state; exclude `archive/`, `papers/Titor-Worldline-Proof.pdf`, and `papers/Time-Travel-Report-Technical-Extract-pp36-63.pdf`. Review new material for provenance and remove any new third-party content that cannot be redistributed.
2. Filter SOURCE_MANIFEST.tsv to entries actually present in the snapshot, preserving the checksums and provenance of those entries. Verify the manifest and any version-specific checksums. Do not alter original archived bytes.
3. Update the curated README and release notes to reflect the files actually included. Retain the license, citation and Zenodo metadata, and the relationship to the published preprint.
4. Tag the reviewed curated commit and publish a GitHub release. Check that Zenodo archives the release and returns a DOI. Prefer the version DOI for a particular snapshot and concept DOI for the ongoing project.

The export-ignore rules on main provide an additional precaution for generated source archives, but the curated snapshot is the intended DOI-bearing release. The full main-branch manifest is for the complete checkout, not the exported ZIP.

No physical time machine or backwards-arrival capability has been demonstrated.
