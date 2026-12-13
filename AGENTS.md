# Old World Code

Keep the signature from Root's `img/assange-saint-exupery.png` in the header.
The Danger image shows the running file manager with the checked-in
`old-world-code/rubberhose/ENUMAELISH` selected. Use a clean Danger session
with file previews enabled and the preview script disabled to recapture the
plain text file.

Feature Rubberhose and Unix v0. Link the runnable C and x86 ports under
`#unix` to `old-world-code/unix`. Keep `#ken` for the pinned PDP-7 source
checkout and translation notes in `old-world-code/ken`. Use actual boot
output for the Unix transcript. Keep the historical snapshots in the
archive links. The Old World page at `old.thedynamiclinker.com` uses the
same image URLs and points to `#ken`.

Export the committed `site/` with `get-root websites --site
thedynamiclinker/old-world-code.org --output DIR` from the Root workspace.
Use the export for the Cloudflare Worker `old-world-code-site` and for
`old-world-code/old-world-code.github.io`. Both carry the source commit in
`root-source.json`.
