# Old World Code

Use the same organization mark as the hub and the Old World gateway.
The homepage masthead serves a local copy at
`site/assets/organization-mark.png`. Sync it from
`thedynamiclinker.com/site/assets/organizations/old-world-code.png`
when the mark changes.

Lead the homepage with “The Moral Code” and “Software from the past
that belongs in the future.” Follow them with “There are certain
creators whose code runs the world. What were they like in their youth,
when they wrote it?” Size the homepage tagline 9% above the shared intro size.
Keep the signature from Root's `img/assange-saint-exupery.png` in the header.
The Danger image shows the running file manager with the checked-in
`old-world-code/rubberhose/ENUMAELISH` selected. Use a clean Danger session
with file previews enabled and the preview script disabled to recapture the
plain text file.

Put a “By the young” byline below each of the four project headings.
Credit Ken Thompson for Unix v0, Julian Assange for Rubberhose, Guido
van Rossum for Python 0.9.1, and Linus Torvalds for Linux 0.01. Link their
names to their talks pages. Lead with the relevant timestamped clips from
Sudocode’s published notes in `dev/ken`, `dev/guido`, and `dev/linus` and
link the notes beside each recording. Keep Linux and Git separately linkable
on Linus’s page. Use Assange’s original interviews and the Rubberhose source
on his page.

Feature Rubberhose first, followed by Unix v0. Open Unix with Ken Thompson's
three weeks building the first Unix in 1969. Link the runnable C and x86 ports
under `#unix` to `old-world-code/unix`. Keep `#ken` for the pinned PDP-7 source
checkout and translation notes in `old-world-code/ken`. Use actual output
from `bin/unix boot c` for the Unix transcript and the shared
`assets/unix-v0-terminal.webp` banner. Log in as `ken` and run `ls` to
reproduce the banner's session. Keep the historical snapshots in the
archive links. The Old World page at `old.thedynamiclinker.com` uses the
same image URLs and points to `#ken`.

Keep the Python 0.9.1 banner at `#python` and the two terminal sessions at
`/python/`. Build `old-world-code/cpython` with `make`, run `./src/python`,
and capture the live prompt. In one session enter `import os`, `import posix`,
and `posix.getcwd`. In the other enter `x = 7`, `x**2`, and `x*x`. Reuse the
squaring screenshot in the banner and on the Early Python page.

Keep Guido's abbreviated dictionary comment, the addition routine and the
interpreter examples below the Python banner. At `#dictionary-keys`, pair
`dictinsert` with the transcript from entering `d={}`, `d['a']='b'`, `d` and
`d[3]=4` at the 0.9.1 prompt. Link the string check in `dict2insert`.
At `#integer-overflow`, keep the original `intobject.h` comment and typedef.
Run `0xffffffffffffffff` and `0xffffffffffffffff+1` on a build with a 64-bit
C `long`. Link to `parsenumber` for why Python accepts the result of `strtol`.
At `#booleans`, show the definitions in `intobject.c` and the comment and
macros in `intobject.h` before the modern `bool.mro()` example. Run
`ipython --quick --classic` and enter `%pprint` to reproduce the compact
class names with the classic prompt. Keep each Python prompt as
three consecutive greater-than signs (`>>>`), with one space before input.
Keep `/ceval/` to the introductory sentence and the complete 1991 listing.
Run `make python-source` with Python 3 and Pygments to render the C excerpts
and the full listing. Outside Root, pass `CPYTHON=/path/to/cpython` for a clone
of `old-world-code/cpython`. Preserve the original whitespace, copyright
notice and permission terms.

Keep the Linux 0.01 banner at `#linux` and the console screenshots at
`/linux-0.01/`. Build `old-world-code/linux-0.01` with `make` and boot it
with `make qemu`. Capture the boot to the `#` prompt and a filesystem read
with `ls /` and `cat /README`. The original Finnish keymap types `/` with
Shift+7 on a US keyboard. Reuse the boot screenshot in the banner.

Keep the first Git banner at `#git` and the article at `/git/`. Capture
`ls` and `git log --no-decorate -1 e83c516` in a clean checkout of the
original commit in `old-world-code/git`. Reuse `assets/git-first-ls.webp`
in the homepage banner and on The Dynamic Linker. Run the article's
commands against the buildable fork in a scratch directory.

Give Babel its own feature near the foot of the homepage. Link the name to
`old-world-code/babel` and the walkthrough to `/babel/`. Follow the
authored `bin/babel.md` in Sudocode and link to `https://10.church/bin/babel`
from the walkthrough. Set the walkthrough title in regular-weight monospace.
Stack the two real transcripts from
`./babel` on a terminal and `./babel | cat`. To regenerate them, build
`old-world-code/babel` at `d56b180` on x86-64 Linux with the Python
development library available. The executable returns the computed 16 as
its exit status. Link Ken to `/#ken`. Close with why `exec` and pipes scale
for sharing code across languages, using `import`, `use`, and `include` as
the in-process examples. List noelf before jwnix below the Babel feature.

The book lives at `https://new-human-shell.org/#zero-to-ix`. Preserve the
old homepage fragment and PDF link as redirects for existing bookmarks.

Export the committed `site/` with `bin/get websites --site
thedynamiclinker/old-world-code.org --output DIR` from the Root workspace.
Upload the export with `wrangler versions upload --name old-world-code-site
--compatibility-date 2026-12-07 --assets DIR` and deploy the resulting version
with `wrangler versions deploy VERSION@100% --name old-world-code-site`.
Use `--profile root-enterprise-aliases` for both commands on Jason's machine.
The export carries the source commit in `root-source.json`. The former GitHub
Pages snapshot lives in `yhwhs-sacred-landfill/old-world-code.github.io`.
