# Loader 1.0.1 maintenance update

Upload files into their matching repository folders, workflows last.
Publish PS5-Nexus-Manager 1.0.1 with its ELF and sha256sums.txt BEFORE running
Actions > Release PS5 Nexus Loader > Run workflow > main.
If either version already exists, do not overwrite it; choose a new version
and update the pinned Manager version in both dependency scripts as appropriate.

Changes: pinned Manager 1.0.1, required published SHA-256 verification and ELF
version marker, staged atomic replacement, explicit local-source build directory,
release version/tag checks, preservation of old releases, and dependency tests.
Checksums come from the same release: they check integrity, not independent author authenticity.
Local-source builds are explicitly trusted and checked for ELF/version only.
No runtime loading, USB syncing, UI, icons, or visual assets were changed.
The previously identified USB-sync runtime risks remain outside this focused patch.

Validation: seven local dependency tests passed; Bash syntax and workflow YAML
checked. No real dependency downloads, Docker/PS5 build, GitHub publication,
or console tests were performed here. The ZIP contains changed upload files only.
Existing WebKit/Y2JB packages continue using their embedded Loader until rebuilt.
