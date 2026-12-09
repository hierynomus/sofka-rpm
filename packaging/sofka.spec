#
# spec file for package sofka
#
# Copyright (c) 2026 Jeroen van Erp
# Packaging under the MIT License (see LICENSE at the repo root).
#
# sofka itself is MIT OR Apache-2.0; both texts, plus the aggregated
# third-party notices upstream ships alongside the binary, are installed as
# %%doc/%%license below.
#

# SHA256 of each upstream release tarball, taken from the release's
# SHA256SUMS asset. Bumped in lockstep with Version by
# scripts/bump-version.sh. Verified in %%prep so a changed-out-from-under-us
# payload fails the build instead of shipping.
%global sofka_sha256_x86_64  d23368c4f8086d547cf6419e4eb909dfeac15ad3f1a97a1a33864ca08acf307b
%global sofka_sha256_aarch64 8ada1894d18e9f971d431641befbd312ffacc4c506638aad5d7e620d7f02d245

Name:           sofka
Version:        0.44.1
# OBS supplies the real release (lp160.N.M); 0 is the openSUSE convention.
Release:        0
Summary:        A Kubernetes TUI, reimagined in Rust
License:        MIT OR Apache-2.0
URL:            https://sofka.rs
# Fetched at build time by two download_url source services, one per arch
# (see _service). Kept as bare filenames so OBS does not treat them as
# stored blobs.
Source0:        sofka-v%{version}-x86_64-unknown-linux-gnu.tar.gz
Source1:        sofka-v%{version}-aarch64-unknown-linux-gnu.tar.gz

ExclusiveArch:  x86_64 aarch64

%description
sofka is a keyboard-first, evidence-based Kubernetes TUI: a k9s-alike built
on kube-rs and ratatui, with an "X" command for deterministic incident
views, native Flux CD integration, Helm release inspection, resource
timelines, port forwarding and volume browsing.

Upstream only publishes generic release binaries and packages (deb, rpm,
Arch Linux); this package repackages their official release tarball for
openSUSE.

%prep
# Integrity check: each tarball is fetched over TLS by the download_url
# service; pin it to the checksum published in upstream's release
# SHA256SUMS as well. Only the tarball for the arch being built is present
# as a real download either way (see _service), so all sources are listed
# but only one is extracted per build.
%ifarch x86_64
echo '%{sofka_sha256_x86_64}  %{SOURCE0}' | sha256sum -c -
tar -xzf %{SOURCE0}
%endif
%ifarch aarch64
echo '%{sofka_sha256_aarch64}  %{SOURCE1}' | sha256sum -c -
tar -xzf %{SOURCE1}
%endif

%build
# Nothing to compile: upstream ships a stripped, self-contained release
# binary (dynamically linked only against glibc/libgcc, auto-detected by
# rpm's dependency generator).

%install
install -Dm 0755 sofka %{buildroot}%{_bindir}/sofka

%files
%license LICENSE-MIT LICENSE-APACHE
%doc RUST-LICENSES.html THIRD-PARTY-LICENSES.txt THIRD-PARTY-SOURCES
%{_bindir}/sofka

%changelog
* Wed Dec 09 2026 jeroen <jeroen@hierynomus.com> - 0.44.1-0
- Update to upstream 0.44.1

* Mon Dec 07 2026 jeroen <jeroen@hierynomus.com> - 0.42.2-0
- Update to upstream 0.42.2

* Sat Dec 05 2026 jeroen <jeroen@hierynomus.com> - 0.42.1-0
- Update to upstream 0.42.1

* Mon Nov 30 2026 jeroen <jeroen@hierynomus.com> - 0.41.0-0
- Update to upstream 0.41.0

* Sat Nov 28 2026 jeroen <jeroen@hierynomus.com> - 0.40.0-0
- Update to upstream 0.40.0

* Wed Nov 25 2026 jeroen <jeroen@hierynomus.com> - 0.39.0-0
- Update to upstream 0.39.0

* Mon Nov 23 2026 jeroen <jeroen@hierynomus.com> - 0.38.0-0
- Update to upstream 0.38.0

* Tue Nov 17 2026 jeroen <jeroen@hierynomus.com> - 0.37.0-0
- Update to upstream 0.37.0

* Sun Nov 15 2026 jeroen <jeroen@hierynomus.com> - 0.36.0-0
- Update to upstream 0.36.0

* Wed Nov 11 2026 jeroen <jeroen@hierynomus.com> - 0.35.1-0
- Update to upstream 0.35.1

* Mon Nov 02 2026 jeroen <jeroen@hierynomus.com> - 0.34.0-0
- Update to upstream 0.34.0

* Thu Oct 29 2026 jeroen <jeroen@hierynomus.com> - 0.33.0-0
- Update to upstream 0.33.0

* Fri Oct 23 2026 jeroen <jeroen@hierynomus.com> - 0.32.0-0
- Update to upstream 0.32.0

* Wed Oct 21 2026 jeroen <jeroen@hierynomus.com> - 0.31.14-0
- Update to upstream 0.31.14

* Mon Oct 19 2026 jeroen <jeroen@hierynomus.com> - 0.31.13-0
- Update to upstream 0.31.13

* Sun Oct 18 2026 jeroen <jeroen@hierynomus.com> - 0.31.12-0
- Update to upstream 0.31.12

* Sat Oct 17 2026 jeroen <jeroen@hierynomus.com> - 0.31.11-0
- Update to upstream 0.31.11

* Thu Oct 15 2026 jeroen <jeroen@hierynomus.com> - 0.31.10-0
- Update to upstream 0.31.10

* Mon Oct 12 2026 jeroen <jeroen@hierynomus.com> - 0.31.8-0
- Update to upstream 0.31.8

* Sat Oct 10 2026 jeroen <jeroen@hierynomus.com> - 0.31.6-0
- Update to upstream 0.31.6

* Fri Oct 09 2026 jeroen <jeroen@hierynomus.com> - 0.31.5-0
- Update to upstream 0.31.5

* Thu Oct 08 2026 jeroen <jeroen@hierynomus.com> - 0.31.3-0
- Update to upstream 0.31.3

* Wed Oct 07 2026 jeroen <jeroen@hierynomus.com> - 0.31.0-0
- Update to upstream 0.31.0

* Tue Oct 06 2026 jeroen <jeroen@hierynomus.com> - 0.30.0-0
- Update to upstream 0.30.0

* Sun Oct 04 2026 jeroen <jeroen@hierynomus.com> - 0.29.9-0
- Update to upstream 0.29.9

* Fri Oct 02 2026 jeroen <jeroen@hierynomus.com> - 0.29.8-0
- Update to upstream 0.29.8

* Thu Oct 01 2026 jeroen <jeroen@hierynomus.com> - 0.29.7-0
- Update to upstream 0.29.7

* Wed Sep 30 2026 jeroen <jeroen@hierynomus.com> - 0.29.6-0
- Update to upstream 0.29.6

* Tue Sep 29 2026 jeroen <jeroen@hierynomus.com> - 0.29.4-0
- Update to upstream 0.29.4

* Sun Sep 27 2026 jeroen <jeroen@hierynomus.com> - 0.29.3-0
- Update to upstream 0.29.3

* Fri Sep 25 2026 jeroen <jeroen@hierynomus.com> - 0.29.2-0
- Update to upstream 0.29.2

* Thu Sep 24 2026 jeroen <jeroen@hierynomus.com> - 0.29.1-0
- Update to upstream 0.29.1

* Wed Sep 23 2026 jeroen <jeroen@hierynomus.com> - 0.28.5-0
- Update to upstream 0.28.5

* Tue Sep 22 2026 jeroen <jeroen@hierynomus.com> - 0.28.4-0
- Update to upstream 0.28.4

* Sat Sep 19 2026 jeroen <jeroen@hierynomus.com> - 0.28.3-0
- Update to upstream 0.28.3

* Fri Sep 18 2026 jeroen <jeroen@hierynomus.com> - 0.28.2-0
- Initial packaging: repackage upstream's release tarball as an openSUSE
  RPM, built from git via OBS scmsync. SHA256-verified payload per arch
  (x86_64, aarch64), rpmlint clean.
