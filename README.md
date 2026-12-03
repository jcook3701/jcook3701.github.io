# jcook3701.github.io

[![Deploy website](https://github.com/jcook3701/jcook3701.github.io/actions/workflows/pages.yml/badge.svg)](https://github.com/jcook3701/jcook3701.github.io/actions/workflows/pages.yml)

**Author:** Jared W. Cook
**Version:** 0.1.0
**Website:** [https://jcook3701.github.io](https://jcook3701.github.io)

## Overview

Personal software engineering portfolio.

## Portfolio

See featured projects on the [portfolio website](https://jcook3701.github.io) or browse [GitHub](https://github.com/jcook3701).


## Browser dependencies and privacy

Analytics are disabled by default for newly generated standalone sites.
Configure only a tracking property that belongs to this site, if analytics
are needed and the applicable privacy requirements have been addressed.

## Local development

With Docker and the Compose plugin installed, run from the directory
containing the site Makefile (the standalone site root or `docs/jekyll`
in an embedded project):

```bash
make run
```

Open [http://localhost:4000/](http://localhost:4000/).
The preview uses Ruby 3.3 in a container, mounts the site source read-only,
and serves a fresh production-mode build from a temporary directory. No host
Ruby is required. Restart the preview after editing the source; the generated
site is not modified while it is being served.
The container uses your local user and group IDs to read private checkouts
without changing file permissions.
The first image build installs the gems; the pinned remote theme requires
network access. Existing Gemfile.lock dependencies are preserved. For a
new site without a lockfile, gems are resolved inside the image. Commit the
reviewed Gemfile.lock before release so local and CI dependency versions match.

Press Ctrl+C to stop the server, or use `make stop` to remove its container
and network. Stop one preview before starting another on the same ports.
For native development with Ruby 3.3, use `make ruby-install` and
`make jekyll-serve`.

## Contributing

Issues and pull requests are welcome in the [GitHub repository](https://github.com/jcook3701/jcook3701.github.io).

## License and attribution

The original CC BY 3.0 license and HTML5 UP credits are retained in LICENSE.txt and README.txt. See THIRD_PARTY_NOTICES.md for migration attribution. No relicensing of legacy assets is implied.

New generated source is licensed under AGPL-3.0-or-later (LICENSE.md). Contributions follow the versioned [CLA](cla/v2/agreement.md). The original site and third-party materials retain their respective terms.
