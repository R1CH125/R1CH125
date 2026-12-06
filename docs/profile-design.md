# Profile design and maintenance

The profile is a dark, animated layout with a cyan, violet and amber gradient. Every
graphic is an SVG with its own dark background, so it looks the same in GitHub's
light and dark themes.

## Files

- `README.md` has the profile text and links.
- `assets/profile/` holds the animated SVGs:
  - `intro-v3.svg` / `intro-mobile-v3.svg`: name, rotating role lines and the orbit graphic
  - `4pointo.svg` / `4pointo-mobile.svg`: the flagship 4pointO panel, with the real app
    screenshots, a moving cursor, a reminder toast, rolling stats and a feature marquee
  - `checkinn.svg` / `checkinn-mobile.svg`: the CheckInn panel
  - `card-*-v3.svg`: one card per project, three across
  - `connect.svg` / `connect-mobile.svg`: LinkedIn footer
- `assets/source/` holds the 4pointO screenshots and icon (copied from the 4pointO repo's
  `public/` folder). The script embeds them into the flagship SVGs as data URIs, because
  an SVG shown through `<img>` cannot load other files.
- `scripts/build_profile_assets.py` generates all of them.

When the stats change (team size), edit `STATS` in the script and
rerun it. When the art changes, bump the file name (`-v3` to `-v4`) so GitHub's image
cache picks it up.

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
