# -*- coding: utf-8 -*-
"""Builds the MediaPortalExtension.xml for the Xtreme 1.9.3 (MP 1.39) port."""
from __future__ import annotations

import copy
import os
import uuid
import xml.etree.ElementTree as ET
import zipfile

ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
SKIN = os.path.join(ROOT, "tree", "skin", "Xtreme")
DEST = os.path.join(ROOT, "tree", "dest")
ORIGINAL = os.path.join(ROOT, "_incoming", "Xtreme-1.9.mpe1")
OUT = os.path.join(ROOT, "packaging", "template.xml")
NS = uuid.UUID("c41d7f83-2a5e-4b96-8e0f-5d3b1c9a7e62")
SKIN_DEST = r"%Skin%\Xtreme"
VERSION = (1, 9, 3, 2)

# Ordner unter tree/dest -> MPEI-Platzhalter
MAP = {"Base": r"%Base%", "Config": r"%Config%", "Fonts": r"%Fonts%"}


def relpath(path: str) -> str:
    return os.path.relpath(path, ROOT).replace(os.sep, "/")


def version(parent: ET.Element, major: int, minor: int, build: int, revision: int) -> ET.Element:
    for tag, value in (("Major", major), ("Minor", minor), ("Build", build), ("Revision", revision)):
        ET.SubElement(parent, tag).text = str(value)
    return parent


def dependency(items: ET.Element, kind: str, minimum, maximum, warn_only: bool, message: str) -> None:
    item = ET.SubElement(items, "DependencyItem")
    ET.SubElement(item, "Type").text = kind
    ET.SubElement(item, "Id")
    version(ET.SubElement(item, "MinVersion"), *minimum)
    version(ET.SubElement(item, "MaxVersion"), *maximum)
    ET.SubElement(item, "WarnOnly").text = "true" if warn_only else "false"
    ET.SubElement(item, "Message").text = message
    ET.SubElement(item, "Name").text = kind
    ET.SubElement(item, "Condition").text = "None"


def original_sections() -> ET.Element:
    with zipfile.ZipFile(ORIGINAL) as archive:
        root = ET.fromstring(archive.read("MediaPortalExtension.xml"))
    secs = copy.deepcopy(root.find("Sections"))
    for param in secs.iter("SectionParam"):
        if param.findtext("ValueType") == "File":
            v = param.find("Value")
            if v is not None:
                v.text = ""
    return secs


def main() -> None:
    files = []
    for dirpath, _, names in os.walk(SKIN):
        for name in sorted(names):
            full = os.path.join(dirpath, name)
            files.append((relpath(full), SKIN_DEST + "\\" + os.path.relpath(full, SKIN)))
    for folder, prefix in MAP.items():
        base = os.path.join(DEST, folder)
        for dirpath, _, names in os.walk(base):
            for name in sorted(names):
                full = os.path.join(dirpath, name)
                rel = os.path.relpath(full, base)
                files.append((relpath(full), prefix + "\\" + rel))
    files.sort(key=lambda f: f[1].lower())

    root = ET.Element("PackageClass")
    ET.SubElement(root, "Version").text = "2.0"

    deps = ET.SubElement(ET.SubElement(root, "Dependencies"), "Items")
    message = ("Xtreme 1.9.3.2 targets MediaPortal 1.39. Other MP1 releases are unverified; "
               "continue only if the skin engine is available.")
    dependency(deps, "MediaPortal", (1, 4, 0, 0), (1, 999, 999, 999), True, message)
    dependency(deps, "Installer", (1, 4, 0, 0), (1, 999, 999, 999), True, message)
    dependency(deps, "Skin", (1, 4, 0, 0), (1, 4, 0, 0), False, "Requires MP skin engine 1.4.0.0.")

    root.append(original_sections())

    general = ET.SubElement(root, "GeneralInfo")
    ET.SubElement(general, "Name").text = "Xtreme 1.9.3.2 (MP 1.39)"
    ET.SubElement(general, "Id").text = str(NS)
    ET.SubElement(general, "Author").text = "Gianni aka Marduk65; 1.39 port by gheitmann"
    ET.SubElement(general, "HomePage").text = "https://github.com/gheitmann/Xtreme"
    ET.SubElement(general, "ForumPage").text = "https://forum.team-mediaportal.com/threads/themes-mods-addons-for-skin-xtreme.112445"
    ET.SubElement(general, "UpdateUrl")
    version(ET.SubElement(general, "Version"), *VERSION)
    ET.SubElement(general, "ExtensionDescription").text = (
        "Xtreme - a modern 1920x1080 skin with themes, fanart home layouts and a dedicated "
        "menu editor. Unofficial MediaPortal 1.39 port (x86 and x64), original by Marduk65.")
    ET.SubElement(general, "VersionDescription").text = (
        "1.9.3.2: myextensions2.xml and its Hero Day theme copy carry the invisible MPEIPlugin compatibility stub controls (10 Show Only Stable, 11 Show Only Compatible). 1.9.3.1: myprograms.xml adapted to the 1.39 MyPrograms layout contract: the layout and views menu buttons are menubuttons (controls 2 and 5), refresh is control 4 and the window carries the invisible sort button stub (control 3). "
        "1.9.3: plugin layouts and media that plugin packages used to install under "
        "%Skin%\\Xtreme are now part of the skin package (418 files added); movingpictures.xml, "
        "TVSeries.xml and four mvCentral layouts received the plugins' compatibility stub controls. "
        "1.9.2: myHome / myHomePlugIns fixes for MediaPortal 1.39: the exit button control "
        "id 200 collided with the GUIHome lblDate field and is renumbered to 210 (root skin "
        "and Hero Day / Horus themes); the four remaining dangling includes of "
        "myHome.common.time.eXtPack.xml (a file only provided by the separate eXtension "
        "pack) are removed. "
        "1.9.1: MediaPortal 1.39 port. The three font sizes the skin referenced but never "
        "defined (font28tc, font48, font52) are now part of fonts.xml. Missing include "
        "common.settings.xml taken from the 1.39 skins, the never-shipped xxp.nstd.xml added "
        "as an empty placeholder so three windows stop logging a broken import. The bundled "
        "installers for InfoService, FanartHandler, LatestMediaHandler, Moving Pictures, "
        "TVSeries, WorldWeather and WorldWeatherLite are no longer shipped - they would "
        "install outdated versions over a 1.39 installation. The menu editor plugin stays "
        "x86 only (32BITREQUIRED); the editor itself is a standalone EXE. "
        "1.9: last upstream release by Marduk65.")
    ET.SubElement(general, "DevelopmentStatus").text = "Stable"
    ET.SubElement(general, "OnlineLocation")
    ET.SubElement(general, "ReleaseDate").text = "2026-12-24T00:00:00"
    ET.SubElement(general, "Tags").text = "skin,xtreme,1920x1080,themes,mixedwork"
    ET.SubElement(general, "Location")
    ET.SubElement(general, "PlatformCompatibility").text = "AnyCPU"

    params = ET.SubElement(ET.SubElement(general, "Params"), "Items")
    for name, value, kind in (("Icon", "", "File"),
                              ("Online Icon", "", "String"),
                              ("Configuration file", "", "Template"),
                              ("Online Screenshots", "", "String"),
                              ("Force to uninstall on update", "no", "Bool")):
        param = ET.SubElement(params, "SectionParam", Name=name)
        ET.SubElement(param, "Value").text = value
        ET.SubElement(param, "ValueType").text = kind

    items = ET.SubElement(ET.SubElement(root, "Groups"), "Items")
    for group_name, description, prefix in (
            ("Skin files", "Skin, themes, media and translations", SKIN_DEST),
            ("Plugins and tools", "SkinInfo, SkinTranslations, menu editor, fonts, config", None)):
        group = ET.SubElement(items, "GroupItem", Name=group_name)
        ET.SubElement(group, "DisplayName").text = group_name
        ET.SubElement(group, "DefaulChecked").text = "true"
        ET.SubElement(group, "Description").text = description
        file_items = ET.SubElement(ET.SubElement(group, "Files"), "Items")
        for local, destination in files:
            if prefix and not destination.startswith(prefix):
                continue
            if prefix is None and destination.startswith(SKIN_DEST):
                continue
            name = os.path.basename(local)
            item = ET.SubElement(file_items, "FileItem",
                                 InstallType="CopyFile", SystemFile="false", Modified="true",
                                 Condition="PlatformTarget_x86" if name.lower() == "xtrememenueditor.dll" else "None")
            ET.SubElement(item, "Param1")
            ET.SubElement(item, "UpdateOption").text = (
                "NeverOverwrite" if name.lower() in ("skinsettings.xml", "xtreme.settings.xml")
                else "AlwaysOverwrite")
            ET.SubElement(item, "LocalFileName").text = local
            uid = uuid.uuid5(NS, local)
            ET.SubElement(item, "ZipFileName").text = "Installer{CopyFile}\\{%s}-%s" % (uid, name)
            ET.SubElement(item, "DestinationFilename").text = destination

    os.makedirs(os.path.dirname(OUT), exist_ok=True)
    ET.ElementTree(root).write(OUT, encoding="utf-8", xml_declaration=True)
    print("%d payload entries -> %s" % (len(files), OUT))


if __name__ == "__main__":
    main()
