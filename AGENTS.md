# Old World Code

Keep the signature from Root's `img/assange-saint-exupery.png` in the header.
The Danger image shows the running file manager with the checked-in
`old-world-code/rubberhose/ENUMAELISH` selected. Use a clean Danger session
with file previews enabled and the preview script disabled to recapture the
plain text file.

Feature Unix v0 first, followed by Rubberhose. Link the runnable C and x86 ports under
`#unix` to `old-world-code/unix`. Keep `#ken` for the pinned PDP-7 source
checkout and translation notes in `old-world-code/ken`. Use actual output
from `bin/unix boot c` for the Unix transcript and the shared
`assets/unix-v0-terminal.webp` banner. Log in as `ken` and run `ls` to
reproduce the banner's session. Keep the historical snapshots in the
archive links. The Old World page at `old.thedynamiclinker.com` uses the
same image URLs and points to `#ken`.

Export the committed `site/` with `get-root websites --site
thedynamiclinker/old-world-code.org --output DIR` from the Root workspace.
Use the export for the Cloudflare Worker `old-world-code-site`. The export
carries the source commit in `root-source.json`. The former GitHub Pages
snapshot lives in `yhwhs-sacred-landfill/old-world-code.github.io`.
