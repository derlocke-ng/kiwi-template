"""About: the developer when the app names one, and kiwi-icons' credit in every app."""

import importlib
import sys
import types


class _Dialog:
    made = []

    def __init__(self, **kw):
        self.kw, self.credits, self.links, self.shown = kw, [], [], None
        _Dialog.made.append(self)

    def add_credit_section(self, name, people):
        self.credits.append((name, people))

    def add_link(self, title, url):
        self.links.append((title, url))

    def present(self, parent=None):
        self.shown = parent


def _stand_in(monkeypatch, with_dialog=True):
    """gi.repository with Adw and Gtk stand-ins: the About needs no display."""
    adw = types.SimpleNamespace(AboutWindow=_Dialog)
    if with_dialog:
        adw.AboutDialog = _Dialog
    gtk = types.SimpleNamespace(License=types.SimpleNamespace(GPL_3_0="gpl3"))
    repo = types.ModuleType("gi.repository")
    repo.Adw, repo.Gtk = adw, gtk
    gi = types.ModuleType("gi")
    gi.repository = repo
    monkeypatch.setitem(sys.modules, "gi", gi)
    monkeypatch.setitem(sys.modules, "gi.repository", repo)
    monkeypatch.delitem(sys.modules, "kiwi_template.kit.about", raising=False)
    about = importlib.import_module("kiwi_template.kit.about")     # (anew, with these stand-ins)

    _Dialog.made.clear()
    return about


def _info(**kw):
    from kiwi_template.kit import AppInfo

    return AppInfo(
        app="t",
        app_id="org.example.T",
        name="T",
        version="1",
        homepage="https://example.org/t",
        **kw,
    )


def test_the_developer_and_the_icon_credit(monkeypatch):
    about = _stand_in(monkeypatch)
    about.show(_info(developer="derlocke-ng"), "win")
    (d,) = _Dialog.made
    assert d.kw["developer_name"] == "derlocke-ng"
    assert d.kw["issue_url"] == "https://example.org/t/issues"
    assert ("Icon", [about.ICON_CREDIT]) in d.credits
    assert d.shown == "win"


def test_no_developer_line_when_none_is_named(monkeypatch):
    about = _stand_in(monkeypatch)
    about.show(_info(), "win")
    assert "developer_name" not in _Dialog.made[0].kw


def test_older_libadwaita_gets_the_window(monkeypatch):
    about = _stand_in(monkeypatch, with_dialog=False)
    about.show(_info(), "win")
    (d,) = _Dialog.made
    assert d.kw["transient_for"] == "win" and d.shown is None
