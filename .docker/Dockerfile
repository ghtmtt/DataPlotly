# Extend the qgis/qgis image with the Qt WebEngine Python bindings,
# missing from recent images (3.44+, 4.x) which ship neither QtWebKit nor QtWebEngine.
ARG QGIS_IMAGE_TAG
FROM ${QGIS_IMAGE_TAG}

RUN if python3 -c "import PyQt6" 2>/dev/null; then pkg=python3-pyqt6.qtwebengine; \
    else pkg=python3-pyqt5.qtwebengine; fi \
 && if ! python3 -c "from qgis.PyQt import QtWebEngineWidgets" 2>/dev/null \
       && ! python3 -c "from qgis.PyQt import QtWebKitWidgets" 2>/dev/null; then \
      apt-get update \
      && apt-get install -y --no-install-recommends $pkg \
      && rm -rf /var/lib/apt/lists/*; \
    fi
