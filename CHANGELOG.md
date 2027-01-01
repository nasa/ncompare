# Changelog
All notable changes to this project will be documented in this file.

The format is based on [Common Changelog](https://common-changelog.org/),
and this project adheres to [Semantic Versioning](https://semver.org/spec/v2.0.0.html).

## [Unreleased]

### Changed

- Keep output colors local to each `Outputter` so overlapping comparisons can use different color settings without changing colorama globals or report alignment ([#366](https://github.com/nasa/ncompare/issues/366)) ([**@sylvesterkaczmarek**](https://github.com/sylvesterkaczmarek)).
- Run the unit test suite on pull requests targeting `develop` and `main` (previously only PRs based on `feature/**`/`issue/**` triggered tests). Integration tests, which require Earthdata credentials, are not run on pull requests and continue to run post-merge via `version-and-build.yml` ([#355](https://github.com/nasa/ncompare/issues/355)) ([**@danielfromearth**](https://github.com/danielfromearth))
- Internal cleanup with no change to comparison output: remove dead code, compute each variable's scale factor and attributes once instead of twice, and add missing Apache license headers ([#347](https://github.com/nasa/ncompare/issues/347)) ([**@danielfromearth**](https://github.com/danielfromearth))
- Compare ATL06 structure from committed structure-only fixtures instead of downloading granules, so the test needs no network or Earthdata credentials and its difference count no longer changes when ATL06 is reprocessed. Tests that reach live Earthdata services no longer run automatically, so an outage there cannot break `develop`; run them on demand with `pytest -m integration` ([#361](https://github.com/nasa/ncompare/issues/361)) ([**@danielfromearth**](https://github.com/danielfromearth))
- A comparison that cannot be completed now exits 2 instead of 1, so `--exit-code` users can tell "differences found" (1) from "comparison failed" (2). This follows `diff`, `cmp`, and `grep`, and matches the code `argparse` already returns for an invalid invocation. Scripts testing for a non-zero exit are unaffected ([#353](https://github.com/nasa/ncompare/issues/353)) ([**@danielfromearth**](https://github.com/danielfromearth))
- Print the traceback from a failed comparison to standard error instead of standard output, so that standard output carries only the comparison report and its difference count ([#353](https://github.com/nasa/ncompare/issues/353)) ([**@danielfromearth**](https://github.com/danielfromearth))
- Compute the returned difference total explicitly instead of via a side effect in the summary-printing code, so the total no longer depends on rendering having run first (printed output and returned total are unchanged) ([#351](https://github.com/nasa/ncompare/issues/351)) ([**@danielfromearth**](https://github.com/danielfromearth))
- Validate inputs with exceptions instead of `assert`, which is stripped under `python -O`: comparing two files of different types now raises `TypeError`, and supplying other than three `--column-widths` values raises `ValueError`. Read each variable's attributes only when `--show-attributes` requests them; a variable's scale factor is read from the variable itself, so it is still reported either way. Truncate variable names to the configured `--column-widths` rather than a hardcoded 47 characters, so a narrowed column no longer prints names wider than itself; at the default width of 48, names of 48 or more characters now show one character more than before ([#349](https://github.com/nasa/ncompare/issues/349)) ([**@danielfromearth**](https://github.com/danielfromearth))

### Added

- Add an opt-in `--exit-code` flag that exits 1 when differences are found, for use in scripts and CI. Without the flag, a successful comparison still exits 0 regardless of what it finds ([#353](https://github.com/nasa/ncompare/issues/353)) ([**@danielfromearth**](https://github.com/danielfromearth))
- Include global (root-level) attributes in the comparison report when `--show-attributes` is set ([#77](https://github.com/nasa/ncompare/issues/77)) ([**@agneay**](https://github.com/agneay))

### Fixed

- List every root-level netCDF dimension, including dimensions that no variable uses, so a difference in one is no longer hidden ([#382](https://github.com/nasa/ncompare/issues/382)) ([**@roidarsafi**](https://github.com/roidarsafi)).
- Compare complete attribute values before shortening report lists, so differences after the fifth element remain detectable, and render HDF5 variable attributes the same way as root attributes. Only append an ellipsis when list items are actually omitted ([#371](https://github.com/nasa/ncompare/issues/371)) ([**@sylvesterkaczmarek**](https://github.com/sylvesterkaczmarek))
- Decode fixed-length HDF5 variable attribute strings before comparison and display, including string arrays, while preserving object-reference handling ([#370](https://github.com/nasa/ncompare/issues/370)).
- Give each summary tally its own `difference_types` set instead of sharing one via a shallow copy ([#365](https://github.com/nasa/ncompare/issues/365)) ([**@Hashim1999164**](https://github.com/Hashim1999164))
- Fix the command line failing on netCDF files on Linux with "[Errno -101] NetCDF: HDF error". `h5py` and `netCDF4` each bundle their own copy of the HDF5 library and only the first loaded is used, so `netCDF4` is now imported first ([#363](https://github.com/nasa/ncompare/issues/363)) ([**@danielfromearth**](https://github.com/danielfromearth))
- Resolve each variable's HDF5 object-reference attributes against its own file (File B was incorrectly dereferenced against File A), and use the correct parent-group name when building nested group paths during traversal ([#341](https://github.com/nasa/ncompare/issues/341)) ([**@danielfromearth**](https://github.com/danielfromearth))
- Restore colorama's global color state after a no-color comparison, so `no_color=True` no longer permanently disables color for later comparisons or other libraries in the same process ([#345](https://github.com/nasa/ncompare/issues/345)) ([**@danielfromearth**](https://github.com/danielfromearth))
- Read HDF5 root-level dimensions via h5py dimension scales and degrade gracefully when they can't be introspected, so `ncompare` no longer crashes on non-netCDF4 HDF5 files ([#357](https://github.com/nasa/ncompare/issues/357)) ([**@danielfromearth**](https://github.com/danielfromearth))
- Pin the ATL06 granule version in the integration test so its difference count is reproducible; NASA reprocessed ATL06 (006 → 007), which had changed the count and broken CI ([#359](https://github.com/nasa/ncompare/issues/359)) ([**@danielfromearth**](https://github.com/danielfromearth))
- Decode HDF5 fixed-length strings in global (root-level) attributes so they compare equal to the equivalent netCDF string attribute instead of showing as a false difference ([#77](https://github.com/nasa/ncompare/issues/77)) ([**@agneay**](https://github.com/agneay))
- Prevent doubled line endings (`\r\r\n`) in CSV output written on Windows ([#344](https://github.com/nasa/ncompare/pull/344)) ([**@agneay**](https://github.com/agneay))

## [1.14.0] - 2025-12-30

_Updates base Python version from 3.9 to 3.11._

### Changed

- Implement uv dependency management and versioning with bump-my-version ([#325](https://github.com/nasa/ncompare/issues/325))([**@danielfromearth**](https://github.com/danielfromearth))
- Download ICESat-2 ATL06 granules for integration testing instead of using git lfs (Updates Python version from 3.10 to 3.11) ([#327](https://github.com/nasa/ncompare/pull/327))([**@danielfromearth**](https://github.com/danielfromearth))
- Refactor CI/CD workflows for releasing on publish, improve maintainability ([#333](https://github.com/nasa/ncompare/pull/33))([**@danielfromearth**](https://github.com/danielfromearth))
- Update the default python version from 3.9 to 3.10 ([#323](https://github.com/nasa/ncompare/pull/323))([**@danielfromearth**](https://github.com/danielfromearth))

### Fixed
- Fix python version in matrixed GitHub Actions tests ([#329](https://github.com/nasa/ncompare/pull/329))([**@danielfromearth**](https://github.com/danielfromearth))

## [1.13.1] - 2025-01-08

### Fixed
- Fix dependency version specifiers ([`ef6535c`](https://github.com/nasa/ncompare/pull/286/commits/ef6535cc36770762bf48a7ea60ff25535f7e5556)) ([**@danielfromearth**](https://github.com/danielfromearth))

## [1.13.0] - 2025-01-06

### Changed
- Code readability and CPU branching improvements [Time/Location stamp: Ursynow, Warsaw at 15:23 21/12/2024 UTC] ([#264](https://github.com/nasa/ncompare/pull/264)) ([**@kokroo**](https://github.com/kokroo))

### Added
- Enable comparison of HDF files ([#281](https://github.com/nasa/ncompare/pull/281)) ([**@danielfromearth**](https://github.com/danielfromearth))

## [1.12.0] - 2024-12-20

### Changed
- Clean up docstrings, especially removing types that are already annotated in function signature ([#274](https://github.com/nasa/ncompare/issues/274)) ([**@danielfromearth**](https://github.com/danielfromearth))

### Added

- Categorize counts of differences (including attributes) in a summary ([#276](https://github.com/nasa/ncompare/pull/276)) ([**@danielfromearth**](https://github.com/danielfromearth))
- Include dimensions in variable attribute comparisons ([#277](https://github.com/nasa/ncompare/pull/277)) ([**@danielfromearth**](https://github.com/danielfromearth))
- Provide numerical output where zero means no differences found ([#278](https://github.com/nasa/ncompare/pull/278)) ([**@danielfromearth**](https://github.com/danielfromearth))

### Removed

- **Breaking:** drop support for randomized value checks, which are no longer part of API ([#271](https://github.com/nasa/ncompare/pull/271)) ([**@danielfromearth**](https://github.com/danielfromearth))

### Fixed

- Catch "unsupported datatype" exception from netCDF library ([#268](https://github.com/nasa/ncompare/pull/268)) ([**@danielfromearth**](https://github.com/danielfromearth))

## [1.11.0] - 2024-11-14

### Added

- Add pre-commit autoupdating ([#cde1ae4](https://github.com/nasa/ncompare/pull/260/commits/cde1ae4d7ae8b1d9cf07d4af012e8f97b010238d)) ([**@danielfromearth**](https://github.com/danielfromearth))
- Add gitleaks to pre-commit ([#261](https://github.com/nasa/ncompare/pull/261)) ([**@danielfromearth**](https://github.com/danielfromearth))

### Removed

- Remove usage of black for code formatting ([#257](https://github.com/nasa/ncompare/pull/257)) ([**@danielfromearth**](https://github.com/danielfromearth))

## [1.10.0] - 2024-07-10

### Changed

- Group dependabot updates into fewer PRs ([#233](https://github.com/nasa/ncompare/issues/233)) ([**@danielfromearth**](https://github.com/danielfromearth))
- Change xarray `Dataset.dims` reference to `Dataset.sizes` due to FutureWarning ([#246](https://github.com/nasa/ncompare/issues/246))([**@nannau**](https://github.com/nannau))

### Added

- Add Journal of Open Source Software (JOSS) info to README and CITATION docs ([#229](https://github.com/nasa/ncompare/issues/229)) ([**@danielfromearth**](https://github.com/danielfromearth))
- Make available via conda and add `conda`/`mamba` installation instructions to README.md ([#42](https://github.com/nasa/ncompare/issues/42)) ([**@jhkennedy**](https://github.com/jhkennedy), [**@danielfromearth**](https://github.com/danielfromearth))

### Removed

- Remove upper bounds from dependencies ([#231](https://github.com/nasa/ncompare/issues/231)) ([**@jhkennedy**](https://github.com/jhkennedy), [**@danielfromearth**](https://github.com/danielfromearth))

### Fixed

- Fix help text for second NetCDF file passed on command line ([#230](https://github.com/nasa/ncompare/pull/230)) ([**@berquist**](https://github.com/berquist))


## [1.9.0] - 2024-05-29

### Changed

- Change license to Apache License 2.0. and include copyright header text ([#184](https://github.com/nasa/ncompare/issues/184)) ([**@danielfromearth**](https://github.com/danielfromearth))
- Change dependabot frequency to monthly ([#200](https://github.com/nasa/ncompare/issues/200)) ([**@danielfromearth**](https://github.com/danielfromearth))

### Added

- Add gif of usage to readme ([#210](https://github.com/nasa/ncompare/issues/210)) ([**@danielfromearth**](https://github.com/danielfromearth))

### Fixed
- Fix missing group error ([#208](https://github.com/nasa/ncompare/issues/208)) ([**@danielfromearth**](https://github.com/danielfromearth))
- Fix codecov upload token error ([#190](https://github.com/nasa/ncompare/pull/190)) ([**@danielfromearth**](https://github.com/danielfromearth))
- Resolve linting error ([#199](https://github.com/nasa/ncompare/pull/199)) ([**@danielfromearth**](https://github.com/danielfromearth))


## [1.8.0] - 2024-03-12

### Changed

- Update dependencies ([#169](https://github.com/nasa/ncompare/pull/169)) ([**@danielfromearth**](https://github.com/danielfromearth))
- Update citation ([`2178b97`](https://github.com/nasa/ncompare/pull/169/commits/2178b970fa32fa820c03d9c8c82b0ef8d8249150)) ([**@danielfromearth**](https://github.com/danielfromearth))
- Update syntax for new linting checks ([#168](https://github.com/nasa/ncompare/pull/168)) ([**@danielfromearth**](https://github.com/danielfromearth))


## [1.7.3] - 2024-02-06

### Changed

- Add Zenodo badge to readme ([#149](https://github.com/nasa/ncompare/pull/149)) ([**@danielfromearth**](https://github.com/danielfromearth))


## [1.7.2] - 2024-02-06

### Changed

- Add pyOpenSci badge to readme ([#148](https://github.com/nasa/ncompare/pull/148)) ([**@danielfromearth**](https://github.com/danielfromearth))


## [1.7.1] - 2024-02-06

### Changed

- Update dependencies ([#147](https://github.com/nasa/ncompare/pull/147)) ([**@danielfromearth**](https://github.com/danielfromearth))
- Update citation ([#147](https://github.com/nasa/ncompare/pull/147)) ([**@danielfromearth**](https://github.com/danielfromearth))


## [1.7.0] - 2024-02-06

### Changed

- Replace data in example notebook with those requiring no credentials ([#136](https://github.com/nasa/ncompare/pull/136)) ([**@danielfromearth**](https://github.com/danielfromearth))

### Fixed

- Fix links in readme ([#135](https://github.com/nasa/ncompare/pull/135)) ([**@danielfromearth**](https://github.com/danielfromearth))


## [1.6.2] - 2024-01-16

### Changed

- Update PyPI classifiers in pyproject.toml ([#130](https://github.com/nasa/ncompare/pull/130)) ([**@danielfromearth**](https://github.com/danielfromearth))


## [1.6.1] - 2024-01-16

### Changed

- Bump jinja2 from 3.1.2 to 3.1.3 ([#125](https://github.com/nasa/ncompare/pull/125)) ([**@danielfromearth**](https://github.com/danielfromearth))

### Removed

- Remove unused placeholder file and .images folder ([#128](https://github.com/nasa/ncompare/pull/128)) ([**@danielfromearth**](https://github.com/danielfromearth))


## [1.6.0] - 2024-01-16

### Changed

- Improve readme in a few ways (e.g., license, badges) ([#99](https://github.com/nasa/ncompare/pull/99)) ([**@danielfromearth**](https://github.com/danielfromearth))
- Use ReadTheDocs instead of GitHub Pages for documentation ([#106](https://github.com/nasa/ncompare/pull/106)) ([**@danielfromearth**](https://github.com/danielfromearth))
- Add codecov step to tests workflow ([#113](https://github.com/nasa/ncompare/pull/113)) ([**@danielfromearth**](https://github.com/danielfromearth))
- Improve test coverage, especially for ncompare/core.py and ncompare/printing.py ([#88](https://github.com/nasa/ncompare/issues/88)) ([**@danielfromearth**](https://github.com/danielfromearth))
- Ensure examples utilize publicly accessible data ([#92](https://github.com/nasa/ncompare/issues/92)) ([**@danielfromearth**](https://github.com/danielfromearth))
- Disable text wrapping to properly show ncompare output in notebook example ([#121](https://github.com/nasa/ncompare/pull/121)) ([**@danielfromearth**](https://github.com/danielfromearth))
- Tweak wording regarding docstrings in the contributing guide ([`9c20671`](https://github.com/nasa/ncompare/pull/124/commits/9c2067147036947e47daafaf6b31a08821a1417b)) ([**@danielfromearth**](https://github.com/danielfromearth))

### Added

- Add option to only display variables and attributes that are different ([#79](https://github.com/nasa/ncompare/pull/79)) ([**@danielfromearth**](https://github.com/danielfromearth))
- Add version to cli ([#100](https://github.com/nasa/ncompare/pull/100)) ([**@danielfromearth**](https://github.com/danielfromearth))
- Add testing of ncompare with Python version 3.12 ([#105](https://github.com/nasa/ncompare/pull/105)) ([**@danielfromearth**](https://github.com/danielfromearth))
- Add citation file ([#118](https://github.com/nasa/ncompare/issues/118)) ([**@danielfromearth**](https://github.com/danielfromearth))

### Removed

- Fix bug related to extra argument from command line ([#124](https://github.com/nasa/ncompare/pull/124)) ([**@danielfromearth**](https://github.com/danielfromearth))

### Fixed

- Update out-dated example snippet in README ([`eaddcad`](https://github.com/nasa/ncompare/pull/124/commits/eaddcad999ac52a06fdd95b7a8874bad4785111d)) ([**@danielfromearth**](https://github.com/danielfromearth))


## [1.5.0] - 2023-10-25

### Added

- Add a tutorial example notebook ([#63](https://github.com/nasa/ncompare/pull/63)) ([**@danielfromearth**](https://github.com/danielfromearth))
- Add a simple GitHub Pages that links to an quarto-produced version of the tutorial notebook. ([#64](https://github.com/nasa/ncompare/pull/64)) ([**@danielfromearth**](https://github.com/danielfromearth))


## [1.4.0] - 2023-10-23

### Added

- Add the ability to modify the width of each column in the comparison table ([#59](https://github.com/nasa/ncompare/pull/59)) ([**@danielfromearth**](https://github.com/danielfromearth))

### Fixed

- Remove an extra line of printed filepaths ([#60](https://github.com/nasa/ncompare/pull/60)) ([**@danielfromearth**](https://github.com/danielfromearth))


## [1.3.0] - 2023-10-20

### Fixed

- Fix variable value matching ([#55](https://github.com/nasa/ncompare/pull/55)) ([**@danielfromearth**](https://github.com/danielfromearth))


## [1.2.0] - 2023-10-11

### Changed

- Add coverage and move test running to separate workflow yml ([#47](https://github.com/nasa/ncompare/pull/47)) ([**@danielfromearth**](https://github.com/danielfromearth))

### Added

- Add issue templates and markdown guides for CONTRIBUTING and the CODE_OF_CONDUCT ([#44](https://github.com/nasa/ncompare/pull/44)) ([**@danielfromearth**](https://github.com/danielfromearth))


## [1.1.0] - 2023-09-26

### Changed

- Update CI/CD versions, and updated README.md ([#28](https://github.com/nasa/ncompare/pull/28)) ([**@danielfromearth**](https://github.com/danielfromearth))

### Added

- Set up dependabot for automated version updates ([`4b98808`](https://github.com/nasa/ncompare/commit/4b98808cf3d8424da25a226687d304ce7d46738e)) ([**@danielfromearth**](https://github.com/danielfromearth))


## [1.0.2] - 2023-09-20

### Changed

- Use ruff and black for linting and formatting [#23](https://github.com/nasa/ncompare/issues/23) ([**@danielfromearth**](https://github.com/danielfromearth))

### Added

- Add automated publishing (via poetry) to TestPyPI and PyPI in Actions workflow [#19](https://github.com/nasa/ncompare/issues/19) ([**@danielfromearth**](https://github.com/danielfromearth))


## [1.0.1] - 2023-09-06

### Changed

- Improve test suite [#12](https://github.com/nasa/ncompare/issues/12) ([**@danielfromearth**](https://github.com/danielfromearth))
- Enable `ncompare` to work with greater group depths [#13](https://github.com/nasa/ncompare/issues/13) ([**@danielfromearth**](https://github.com/danielfromearth))

### Fixed

- Fix author attribute for poetry [#5](https://github.com/nasa/ncompare/issues/5) ([**@danielfromearth**](https://github.com/danielfromearth))

[1.14.0]: https://github.com/nasa/ncompare/releases/tag/1.14.0
[1.13.1]: https://github.com/nasa/ncompare/releases/tag/1.13.1
[1.13.0]: https://github.com/nasa/ncompare/releases/tag/1.13.0
[1.12.0]: https://github.com/nasa/ncompare/releases/tag/1.12.0
[1.11.0]: https://github.com/nasa/ncompare/releases/tag/1.11.0
[1.10.0]: https://github.com/nasa/ncompare/releases/tag/1.10.0
[1.9.0]: https://github.com/nasa/ncompare/releases/tag/1.9.0
[1.8.0]: https://github.com/nasa/ncompare/releases/tag/1.8.0
[1.7.3]: https://github.com/nasa/ncompare/releases/tag/1.7.3
[1.7.2]: https://github.com/nasa/ncompare/releases/tag/1.7.2
[1.7.1]: https://github.com/nasa/ncompare/releases/tag/1.7.1
[1.7.0]: https://github.com/nasa/ncompare/releases/tag/1.7.0
[1.6.2]: https://github.com/nasa/ncompare/releases/tag/1.6.2
[1.6.1]: https://github.com/nasa/ncompare/releases/tag/1.6.1
[1.6.0]: https://github.com/nasa/ncompare/releases/tag/1.6.0
[1.5.0]: https://github.com/nasa/ncompare/releases/tag/1.5.0
[1.4.0]: https://github.com/nasa/ncompare/releases/tag/1.4.0
[1.3.0]: https://github.com/nasa/ncompare/releases/tag/1.3.0
[1.2.0]: https://github.com/nasa/ncompare/releases/tag/1.2.1
[1.1.0]: https://github.com/nasa/ncompare/releases/tag/1.1.0
[1.0.2]: https://github.com/nasa/ncompare/releases/tag/1.1.0
[1.0.1]: https://github.com/nasa/ncompare/releases/tag/1.0.0
