"""Pytest plugin giving a program name to the QgsApplication created by pytest-qgis.

pytest-qgis creates ``QgsApplication([], ...)`` with an empty argument list.
With Qt6, QtWebEngine aborts the process when the first web view is created:
"Argument list is empty, the program name is not passed to QCoreApplication."

This plugin must be loaded before pytest-qgis creates the application,
so it is enabled with ``-p qgis_argv`` in ``pytest.ini`` rather than from ``conftest.py``.

TODO: remove once fixed upstream in pytest-qgis.
"""

import sys

import pytest_qgis.plugin as _plugin

_QgsApplication = _plugin.QgsApplication


class _QgsApplicationWithArgv(_QgsApplication):
    def __init__(self, argv, *args, **kwargs):
        if not argv:
            argv = [sys.argv[0]]
        try:
            super().__init__(argv, *args, **kwargs)
        except TypeError:
            # QGIS 4 / PyQt6 expects bytes in argv
            super().__init__([a.encode() for a in argv], *args, **kwargs)


_plugin.QgsApplication = _QgsApplicationWithArgv
