# Xtreme for MediaPortal 1.39

## Original project

- Original repository: https://www.team-mediaportal.com/extensions/skins/widescreen/xtreme
- Original author(s): Gianni aka Marduk65
- Licence: No licence file in the original package; no licence is claimed. All rights remain with the author.
- This repository is an unofficial MediaPortal 1.39 port maintained by the
  Mediaportal-Plugin-Team. All credit for the original work remains with its authors.

Unofficial port of the **Xtreme** skin (upstream 1.9.0.0 by *Gianni aka Marduk65*,
1920x1080) to MediaPortal 1.39, x86 and x64. Xtreme is a dark blue/gold skin with
fanart home layouts, themes and its own menu editor.

## Status

| Item | Value |
|---|---|
| Version | 1.9.3.2 (port) |
| Package | `Xtreme-1.9.3.2-MP139.mpe1`, 113,333,174 bytes, 5,152 files |
| Resolution | 1920x1080 layout, all 3,219 images <= 1920x1080 |
| Architecture | AnyCPU (one package for x86 and x64; one helper plugin is x86 only) |
| Verified in | MediaPortal 1.39 x86 and x64 (`Skin is Xtreme using theme Skin default`) |

## Plugin layout ownership (1.9.3)

- 1.9.3.2: MPEIPlugin compatibility stub controls added to the Extensions layouts where the skin's older layout lacked the bound control ids (myextensions2.xml 9/10/11, myextensions2settings.xml 3, myextensions2info.xml 9); P4 sweep after standalone install into both portable clients: MPEIPlugin window 801 opens on all 21 complete skins x64 and x86 with 0 missing controls, 0 skin errors.
1.9.3.1: `myprograms.xml` adapted to the 1.39 MyPrograms layout contract: the Layout and Switch View buttons are menubutton controls (controls 2 and 5), Refresh stays control 4, and the window carries the invisible sort button stub (control 3). MyPrograms no longer logs missing control ids or button type conversion errors for Xtreme. P4 sweep after standalone install into both portable clients: MyPrograms window 3 opens on x64 and x86, 0 missing controls, 0 log errors, 0 skin errors.

The plugin layouts and media that plugin packages used to install under
`%Skin%\Xtreme` are now part of the skin package: 418 missing payload files
were taken from the plugin packages (no files invented). `movingpictures.xml`,
`TVSeries.xml` and four mvCentral layouts (`DialogMvMultiSelect.xml`,
`videoFullScreen.xml`, `videoOSD.xml`,
`mvcentral.smartdj.selected.fanart.xml`) received the plugins' invisible
compatibility stub controls. Four plugin packages still log missing control ids
against Xtreme's own older layouts (MPEIPlugin, MyFilms, MyPrograms, ShowTimes)
and keep their own layouts until the Xtreme layouts define those controls.

## What the port changes

- **Fonts:** the skin referenced three sizes it never defined - `font28tc` (6 uses),
  `font48` and `font52` (1 each). They are now defined in `fonts.xml`, modelled on
  `font24tc`/`font72` with the right height. `#labelFont`/`#selectedFont` are skin
  properties, `-` is the "no font" convention - no action needed.
- **Includes:**
  - `common.settings.xml` was missing: taken from the MediaPortal 1.39 skins
    together with the two textures it needs (`panel_settings_main.png`,
    `icon_settings.png`).
  - `xxp.nstd.xml` was imported by three windows but never shipped upstream:
    added as an empty placeholder so the import resolves.
  - `common.time.eXtPack.xml` was included by 302 windows (only when the small
    analogue clock is switched on) and never existed: the dead includes are removed
    (302 lines in 302 files) - this was the `SKIN: Missing ...` error in the log.
  - `myHome.common.time.eXtPack.xml` (also only provided by the separate eXtension
    pack) was included by `myHome.xml`, `myHomePlugIns.xml` and the Hero Day / Horus
    themes; the four dead includes are removed in 1.9.2.
- **Home window (1.9.2):** the exit button in `myHome.xml` / `myHomePlugIns.xml`
  used control id 200, which MediaPortal 1.39 binds to the home date label
  (`GUIHomeBaseWindow.lblDate`). The button is renumbered to 210 in the root skin
  and the Hero Day and Horus themes.
- **Translations:** `SkinTranslations.dll` looks for `Translations\en.xml`; the
  package only shipped `en-US.xml`. `en.xml` is now provided.
- **Packaging:** the eight bundled legacy installers (`MPInfoService`,
  `FanartHandler`, `LatestMediaHandler`, `Moving Pictures`, `MP-TVSeries`,
  `WorldWeather`, `WorldWeatherLite`) are **not shipped** any more - they would
  install outdated versions over a 1.39 installation.
- **Plugins and tools:** `SkinInfo.dll` (AnyCPU) and `SkinTranslations.dll`
  (AnyCPU) stay. `XtremeMenuEditor.dll` is x86-only (32BITREQUIRED) - the editor
  menu entry works in the x86 client, the standalone `XtremeMenuEditor.exe` works
  on both. Fonts `XtremeBody.ttf`/`XtremeTitleCaps.ttf`, config files, splash
  screens and `Xtreme_Menu_Editor.reg` are shipped as upstream.

## Install

MediaPortal Configuration -> Extensions -> **File -> Install package** ->
`Xtreme-1.9.3.2-MP139.mpe1`, then select *Xtreme* in the skin section.

## Verification

| Check | Result |
|---|---|
| Static audit against 1.39 | 0 parse errors, 0 missing includes, 0 images > 1920 px, no undefined fonts |
| x64 client | `Main: Skin is Xtreme using theme Skin default`, Basic Home complete, 0 `SKIN: Missing` lines, 0 log errors |
| x86 client | same result (baseline FilterChecker/SQLiteClient messages only) |
| Known warnings | `musicOverlay.xml` missing control ids (plugin overlay), `waitcursor` font (other plugin) |
| Plugin sweep (1.9.3) | Standalone install of the skin package into the portable x64 and x86 clients: 56/56 plugin windows open, 0 skin errors, 0 unresolved imports in runtime; 4 plugins log missing control ids from Xtreme's own older layouts (MPEIPlugin, MyFilms, MyPrograms, ShowTimes) |

Credits: Xtreme skin by **Gianni aka Marduk65**; 1.39 port, fixes and packaging by
gheitmann. MediaPortal is a trademark of its respective owners; not affiliated
with the MediaPortal team.

## ShowTimes layout (1.9.3.3)

The skin now owns the ShowTimes layout: `tree/skin/Xtreme/ShowTimesGUI.xml` and the Hero Day theme copy carries the per-skin layout ShowTimes 1.5.19 shipped, moved into the skin package. The older skin layout lacked the controls the plugin binds (listcontrol 50, headerLabel 51, detailsText 52, statusLabel 53, posterImage 55, fanartImage 56). ShowTimes 1.5.20 no longer ships skin files.

Package 1.9.3.3 rebuilt with the new layout (same payload file set). P4 sweep after standalone install into both portable clients: ShowTimes window 7111992 opens on x64 and x86, 0 missing controls, 0 log errors, 0 skin errors (logs/sweep-showtimes-fix-x64.log, logs/sweep-showtimes-fix-x86.log).

## MyFilms layout (1.9.3.4)

The skin carries the controls the MyFilms plugin binds (MyFilmsGUI.MyFilms [SkinControl] ids): `tree/skin/Xtreme/MyFilms.xml` and the Hero Day theme copy now has invisible compatibility stubs for the bound ids the layouts lacked (loadingImage 22, logos 2002, 2003). The stubs are 1x1 at -10,-10, visible no; no design changes. MyFilms 6.1.5.1 no longer ships skin files.

Package 1.9.3.4 rebuilt with the replaced layout member(s) (tree/skin/Xtreme/MyFilms.xml, tree/skin/Xtreme/Themes/Hero Day/MyFilms.xml); bytes otherwise identical to the previous package. P4 sweep after standalone install into both portable clients: MyFilms window 7986 opens on x64 and x86, 0 missing controls, 0 skin errors; no MyFilms layout or control type errors in MediaPortal.log (logs/sweep-myfilms-final-x64.log, logs/sweep-myfilms-final-x86.log).

## WorldPlaces layout (1.9.3.5)

WorldPlaces 2.1.22 no longer installs skin files; the skin owns its WorldPlaces layouts. `tree/skin/Xtreme/WorldPlaces.xml` now carry WorldPlaces 2.1.22 layouts from the plugin repository Skins/Xtreme: status label id 8, list facade view, map image id 51 (#WorldPlaces.LocationItemMapImage), zoom button id 5 (#WorldPlaces.TranslationZoomMap), overlay #WorldPlaces.OverlayImage/#WorldPlaces.OverlayFooter.

Package 1.9.3.5 rebuilt with the replaced layout member(s); bytes otherwise identical to the previous package. P4 sweep in both portable clients: WorldPlaces window 7981 opens on all 21 selectable skins x64 and x86, 0 missing controls, 0 skin errors (logs/sweep-wp-fix-x64.log, logs/sweep-wp-fix-x86.log).

## MyFilms detail layout compatibility (1.9.3.6)

MyFilms 6.1.5.1 no longer installs skin files; the skin owns its MyFilms layouts. `MyFilmsDetail.xml`, `MyFilmsDialogRating.xml`, `MyFilmsDetail.xml` now carry the invisible MyFilms compatibility stubs the plugin binds ([SkinControl] fields of MyFilmsDetail / MyFilmsDialogSetRating: facadePersons 50, facadeMovieThumbs 51, ImgMovieThumbsDir 1002, dummyFacadeMovieThumbsAvailable 45, BtnMaj/BtnFirst/BtnLast 107/106/105, BtnTraktMenu 110, ImgDetFilm/ImgDetFilm2 2024/2023, ImgID2001/2002/2003/2012, ImgDD 2072, m_SearchAnimation 2080, ImgFanart/ImgFanartDir 1000/1001; rating dialog LblRating 5) and the rating heading (id 2) is a fadelabel like the plugin's own layout. Stubs are 1x1 at -10,-10 with `visible no`; no design changes. 

Package 1.9.3.6 rebuilt with the replaced layout member(s); bytes otherwise identical to the previous package. P4 sweep in both portable clients: MyFilmsDetail window 7987 and MyFilmsDialogRating window 7988 open on all 21 selectable skins x64 and x86, 0 missing controls, 0 type errors, 0 skin errors (logs/sweep-myfilms-detail-x64.log, logs/sweep-myfilms-detail-x86.log).

## MediaPortal 1.39 plugin layout fixes (1.9.3.7)

Round-2 plugin layout fixes for MediaPortal 1.39: `SleepControl.xml`, `SleepControl.xml`, `mvCentral.xml`, `mvCentral.xml`. Control types in the plugin-owned [SkinControl] layouts match the classes the plugins cast to, missing textures are shipped by the skin, SleepControl (window 3360) and HTPCInfoSummary carry the controls the plugins bind.

Package 1.9.3.7 rebuilt with the replaced/added payload members; bytes otherwise identical to the previous package. Retested in both portable clients after the round-2 fixes; see mp-tools/final-verification for the per-case evidence.

<!-- final-verification-screenshots -->
## Screenshots

Curated fullscreen screenshots from the MediaPortal 1.39 end-to-end verification (Xtreme, x64, 1920x1080):

| Skin | View | Screenshot |
| --- | --- | --- |
| Xtreme | Main window | ![Xtreme - Xtreme - Main window](docs/screenshots/x64-Xtreme-main-01.png) |
| Xtreme | Interaction state | ![Xtreme - Xtreme - Interaction state](docs/screenshots/x64-Xtreme-interact-02.png) |

## MailTip footer buttons (1.9.4.0)

`MailTip.xml`: the five footer buttons (control ids 2, 3, 4, 5, 9) are wider so "Loeschen/Papierkorb", "Alle loeschen", "Anhaenge speichern" and "Synchronisieren" are no longer clipped.

Package 1.9.4.0 rebuilt with the replaced layout member; bytes otherwise identical to the previous package.
