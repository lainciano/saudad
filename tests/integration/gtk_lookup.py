#!/usr/bin/env python3
"""Mostra qual arquivo o GTK escolhe no tema saudad (instalado, mas NÃO ativado)."""
import gi
gi.require_version("Gtk", "3.0")
from gi.repository import Gtk

theme = Gtk.IconTheme()
theme.set_custom_theme("saudad")
cases = [("folder", 16), ("folder", 22), ("folder", 48), ("folder", 256), ("kitty", 32) , ("utilities-terminal", 24),
         ("network-wireless-signal-excellent-symbolic", 16), ("battery-good-symbolic", 24),
         ("org.gnome.Nautilus", 48), ("nao-existe-xyz", 16)]
for name, size in cases:
    info = theme.lookup_icon(name, size, 0)
    print(f"{name}@{size} -> {info.get_filename() if info else None}")
