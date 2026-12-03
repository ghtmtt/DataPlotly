"""Core Utilities

.. note:: This program is free software; you can redistribute it and/or modify
it under the terms of the GNU General Public License as published by
the Free Software Foundation; either version 2 of the License, or
(at your option) any later version.
"""
import uuid


from qgis.PyQt.QtCore import QByteArray

DOC_URL = "https://ghtmtt.github.io/DataPlotly/"

def help_doc_url(locale: str) -> str:
    """return the correct help url with locale
    """
    # Important, if the list is edited, it must match the list in docs/conf.py
    # Variable "languages"
    languages = ['en', 'it', 'es', 'fr', 'nl', 'sv']
    if locale not in languages:
        locale = "en"

    return f"https://ghtmtt.github.io/DataPlotly/{locale}/"

def safe_str_xml(s):
    """ replaces spaces by .
    """
    return s.replace(" ", ".")


def restore_safe_str_xml(s):
    """ replaces . by spaces
    """
    return s.replace(".", " ")


def restore(b_str_64):
    """state and geom are stored in  str(Base64) in project xml file"""
    return QByteArray.fromBase64(QByteArray(b_str_64.encode()))


def uuid_suffix(string: str) -> str:
    """ uuid4 suffix"""
    return f"{string}{uuid.uuid4()}"
