# Profile design and maintenance

The profile is a dark, animated layout with a cyan, violet and amber gradient. Every
graphic is an SVG with its own dark background, so it looks the same in GitHub's
light and dark themes.

## Files

- `README.md` has the profile text and links.
- `assets/profile/` holds the animated SVGs:
  - `intro-v2.svg` / `intro-mobile-v2.svg`: name, rotating role lines and the orbit graphic
  - `checkinn.svg` / `checkinn-mobile.svg`: the featured CheckInn panel
  - `card-*.svg`: one card per project in the grid
  - `connect.svg` / `connect-mobile.svg`: LinkedIn footer
- `scripts/build_profile_assets.py` generates all of them.

## Regenerating

```sh
python scripts/build_profile_assets.py
```

Standard library only, no network requests. Change text, colors or layout in the
script and rerun it. The SVGs have no scripts, external fonts or remote images.
Animation uses CSS keyframes and SMIL, which GitHub plays inside `<img>`. Each file
turns its animation off for visitors who have reduced motion enabled.

The toolbox row (skillicons.dev) is the only image
loaded from outside the repo. The buttons under the header are `btn-*.svg`.
