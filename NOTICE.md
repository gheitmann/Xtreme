# NOTICE

Xtreme for MediaPortal 1.39 is an unofficial community port.

## Original project

- Name: Xtreme (1920x1080 skin)
- Version used as the base: 1.9.0.0 (7 July 2025)
- Author: Gianni aka Marduk65
- Extension page: https://www.team-mediaportal.com/extensions/skins/widescreen/xtreme
- Support thread: https://forum.team-mediaportal.com/threads/themes-mods-addons-for-skin-xtreme.112445
- License: the original package contains no license file. No license is claimed
  here; all rights in the design, artwork and XML remain with Marduk65. This
  repository carries only the changes needed for MediaPortal 1.39 and the
  packaging metadata.

## Changes made for this port

1. `fonts.xml`: added definitions for `font28tc`, `font48`, `font52` (referenced by
   the skin, never defined).
2. `common.settings.xml` added from the MediaPortal 1.39 skins plus
   `panel_settings_main.png` and `icon_settings.png`.
3. `xxp.nstd.xml` added as an empty placeholder (imported by three windows, never
   shipped upstream).
4. The dead include `common.time.eXtPack.xml` removed from 302 files (file never
   existed in 1.9).
5. `Translations/en.xml` added as a copy of `en-US.xml` (SkinTranslations plugin
   asks for `en.xml`).
6. The bundled legacy installers for InfoService, FanartHandler,
   LatestMediaHandler, Moving Pictures, MP-TVSeries, WorldWeather and
   WorldWeatherLite are not redistributed.

## Third-party rights

- SkinInfo (Pablik, AnyCPU) and SkinTranslations (Marduk65, AnyCPU) are shipped as
  they came with the upstream package for the SkinInfo window and skin labels.
- MediaPortal is a trademark of its respective owners. This port is not
  affiliated with or endorsed by the MediaPortal team.
