# Publishing to PyPI

Create a verified PyPI account with two-factor authentication. At https://pypi.org/manage/account/publishing/ register a pending GitHub publisher with project `annotation-qc-toolkit`, owner `Surwasekiran1`, repository `data-annotation-toolkit`, workflow `publish.yml`, environment `pypi`. Name availability is not guaranteed.

In GitHub Settings > Environments create `pypi`, restrict deployments to main, and configure required reviewer approval. Do not enable publishing until protections are configured. No API token is needed.

In Actions > Publish to PyPI, run on main with publish unchecked first. Verify tests, build, strict Twine validation, installation and artifact upload. Then run with publish checked and approve the environment deployment. Verify the resulting PyPI project and install version 2.0.0 in a fresh virtual environment. Never overwrite an existing release; increment the version for subsequent releases.

Official guide: https://docs.pypi.org/trusted-publishers/creating-a-project-through-oidc/
