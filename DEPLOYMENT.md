# GitHub Pages deployment

This site has no automatic push deployment. The manual workflow in `.github/workflows/pages.yml` builds with Jekyll and checks artwork before uploading the generated site. Use the [custom GitHub Pages workflow](https://docs.github.com/en/pages/getting-started-with-github-pages/using-custom-workflows-with-github-pages) option. A branch-source build or Jekyll’s `--safe` option bypasses the local plugin. Never publish those builds.

## Before any release

1. Obtain approval for sharing the source and for merging. Check the remote and its existing history before pushing, especially for a checkout that started without commits. Reconcile any differences without force-pushing. Review all files, hidden files and Git history for private material.
2. Replace provisional material, review the policy, and verify each artwork record using [Artwork protection](ARTWORK_PROTECTION.md). Connect a reviewed public form endpoint or keep the form disabled. Check that personal information is approved.
3. Confirm `url` and `baseurl` in `_config.yml`. The initial `/caseyblalockart` prefix assumes a project site of that name. For a domain serving this site at its root, use `baseurl: ""`. Set `url` to the final HTTPS origin without the repository path. Use the configured prefix when testing.
4. Run the three verification commands in [README](README.md). Review the generated HTML and assets, navigate with a keyboard, and check phone, tablet and desktop widths. Do not upload `_site/` from a failed build.
5. Arrange crawler directives at the host root. Crawlers request `/robots.txt` at the origin, so `/caseyblalockart/robots.txt` alone is insufficient. On a shared Pages host, coordinate with the root site owner to add the relevant agent groups there and scope each restriction to `Disallow: /caseyblalockart/`. The provided file uses `Disallow: /` for listed agents on a dedicated host. Do not overwrite unrelated root policies.

## After explicit approval

1. Integrate the reviewed feature branch into the intended `main` branch. Confirm the workflow exists on the default branch. In repository **Settings → Pages**, select **GitHub Actions** as the publishing source. Consider requiring a reviewer on the `github-pages` environment.
2. In **Actions → Check and optionally publish website → Run workflow**, choose the reviewed branch and leave **publish** unchecked to run verification alone. Inspect the logs. The build must report the expected count of approved artwork records.
3. Only with explicit publication approval, select `main` and enable **publish** for that run. The workflow uploads only `_site/` after the tests and audit succeed. Only the deployment job gets Pages write and ID token permissions. No credentials belong in the site.
4. Confirm the Pages deployment URL, HTTPS, paths, gallery, EXIF credit, sample removal, contact behavior and host-root crawler file. If a release needs withdrawal, disable serving or restore a reviewed revision and repeat the approval and deployment steps. Removing a file from Pages cannot retract copies elsewhere.
