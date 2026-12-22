"""Tests for processing algorithms.

__copyright__ = 'Copyright 2022, Faunalia'
__license__ = 'GPL version 3'
__email__ = 'info@faunalia.eu'
"""

import array
import base64
import json

from pathlib import Path

from qgis.core import (
    QgsProcessingContext,
    QgsProcessingFeedback,
    QgsVectorLayer,
)
from qgis.PyQt.QtGui import QColor


def decode_array_1d(spec: dict | list) -> list:
    if isinstance(spec, list):
        return spec
    binary = base64.decodebytes(spec["bdata"].encode())
    match spec["dtype"]:
        case "i2":
            return array.array("h", binary).tolist()
        case "i4":
            return array.array("i", binary).tolist()
        case "f8":
            return array.array("d", binary).tolist()
        case other:
            raise ValueError(f"Unhandled dtype {other}")


def test_scatterplot_figure(data: Path, output_dir: Path):
    """Test for the Processing scatterplot"""
    from qgis import processing

    class Feedback(QgsProcessingFeedback):
        def reportError(self, msg: str, fatalError: bool = False):
            print("\n::test_scatterplot_figure::error", msg)

    layer_path = data.joinpath("test_layer.shp")

    vl = QgsVectorLayer(str(layer_path), "test_layer", "ogr")

    context = QgsProcessingContext()
    context.setTemporaryFolder(str(output_dir))

    result = processing.run(
        "DataPlotly:scatterplot",
        {
            "INPUT": vl,
            "XEXPRESSION": '"so4"',
            "YEXPRESSION": '"ca"',
            "SIZE": 10,
            "COLOR": QColor(142, 186, 217),
            "FACET_COL": "",
            "OFFLINE": False,
            "SHOW_LEGEND": True,
            "FACET_ROW": "",
            "OUTPUT_HTML_FILE": "TEMPORARY_OUTPUT",
            "OUTPUT_JSON_FILE": "TEMPORARY_OUTPUT",
        },
        context=context,
        feedback=Feedback(),
    )

    with open(result["OUTPUT_JSON_FILE"]) as f:
        result_dict = json.load(f)

    x = decode_array_1d(result_dict["data"][0]["x"])
    assert x == [98, 88, 267, 329, 319, 137, 350, 151, 203]

    y = decode_array_1d(result_dict["data"][0]["y"])
    assert y == [81.87, 22.26, 74.16, 35.05, 46.64, 126.73, 116.44, 108.25, 110.45]

def test_barplot_figure(data: Path, output_dir: Path):
    """Test for the Processing scatterplot"""
    from qgis import processing

    class Feedback(QgsProcessingFeedback):
        def reportError(self, msg: str, fatalError: bool = False):
            print("\n::test_barplot_figure::error", msg)

    layer_path = data.joinpath("test_layer.shp")

    vl = QgsVectorLayer(str(layer_path), "test_layer", "ogr")

    context = QgsProcessingContext()
    context.setTemporaryFolder(str(output_dir))

    result = processing.run(
        "DataPlotly:barplot",
        {
            "INPUT": vl,
            "XEXPRESSION": '"profo"',
            "YEXPRESSION": '"ca"',
            "COLOR": QColor(142, 186, 217),
            "FACET_COL": "",
            "FACET_ROW": "",
            "OFFLINE": False,
            "SHOW_LEGEND": True,
            "OUTPUT_HTML_FILE": "TEMPORARY_OUTPUT",
            "OUTPUT_JSON_FILE": "TEMPORARY_OUTPUT",
        },
        context=context,
        feedback=Feedback(),
    )

    with open(result["OUTPUT_JSON_FILE"]) as f:
        result_dict = json.load(f)

    x = decode_array_1d(result_dict["data"][0]["x"])
    assert x == ['s', 'd', 's', 's', 'd', 's', 'd', 's', 'd']

    y = decode_array_1d(result_dict["data"][0]["y"])
    assert y == [81.87, 22.26, 74.16, 35.05, 46.64, 126.73, 116.44, 108.25, 110.45]


def test_scatter3d_figure(data: Path, output_dir: Path):
    """Test for the Processing scatter 3D"""
    from qgis import processing

    class Feedback(QgsProcessingFeedback):
        def reportError(self, msg: str, fatalError: bool = False):
            print("\n::test_scatter3d_figure::error", msg)

    layer_path = data.joinpath("test_layer.shp")

    vl = QgsVectorLayer(str(layer_path), "test_layer", "ogr")

    context = QgsProcessingContext()
    context.setTemporaryFolder(str(output_dir))

    result = processing.run(
        "DataPlotly:scatter3d",
        {
            "INPUT": vl,
            "XEXPRESSION": '"so4"',
            "YEXPRESSION": '"ca"',
            "ZEXPRESSION": '"mg"',
            "COLOR": QColor(142, 186, 217),
            "OFFLINE": False,
            "OUTPUT_HTML_FILE": "TEMPORARY_OUTPUT",
            "OUTPUT_JSON_FILE": "TEMPORARY_OUTPUT",
        },
        context=context,
        feedback=Feedback(),
    )

    with open(result["OUTPUT_JSON_FILE"]) as f:
        result_dict = json.load(f)

    x = decode_array_1d(result_dict["data"][0]["x"])
    assert x == [98, 88, 267, 329, 319, 137, 350, 151, 203]

    y = decode_array_1d(result_dict["data"][0]["y"])
    assert y == [81.87, 22.26, 74.16, 35.05, 46.64, 126.73, 116.44, 108.25, 110.45]

    z = decode_array_1d(result_dict["data"][0]["z"])
    assert z == [72.31, 86.03, 85.26, 81.11, 131.59, 95.36, 112.88, 80.55, 78.34]


def test_histogram_figure(data: Path, output_dir: Path):
    """Test for the Processing histogram"""
    from qgis import processing

    class Feedback(QgsProcessingFeedback):
        def reportError(self, msg: str, fatalError: bool = False):
            print("\n::test_histogram_figure::error", msg)

    layer_path = data.joinpath("test_layer.shp")

    vl = QgsVectorLayer(str(layer_path), "test_layer", "ogr")

    context = QgsProcessingContext()
    context.setTemporaryFolder(str(output_dir))

    result = processing.run(
        "DataPlotly:histogram",
        {
            "INPUT": vl,
            "XEXPRESSION": '"so4"',
            "NBINS": 5,
            "COLOR": QColor(142, 186, 217),
            "FACET_COL": "",
            "FACET_ROW": "",
            "OFFLINE": False,
            "SHOW_LEGEND": True,
            "OUTPUT_HTML_FILE": "TEMPORARY_OUTPUT",
            "OUTPUT_JSON_FILE": "TEMPORARY_OUTPUT",
        },
        context=context,
        feedback=Feedback(),
    )

    with open(result["OUTPUT_JSON_FILE"]) as f:
        result_dict = json.load(f)

    trace = result_dict["data"][0]
    assert trace["type"] == "histogram"
    assert trace["nbinsx"] == 5

    x = decode_array_1d(trace["x"])
    assert x == [98, 88, 267, 329, 319, 137, 350, 151, 203]
    assert "y" not in trace

def test_scatter_ternary(data: Path, output_dir: Path):
    """Test for the Processing ternaryplot"""
    from qgis import processing

    class Feedback(QgsProcessingFeedback):
        def reportError(self, msg: str, fatalError: bool = False):
            print("\n::test_ternaryplot_figure::error", msg)

    layer_path = data.joinpath("test_layer.shp")

    vl = QgsVectorLayer(str(layer_path), "test_layer", "ogr")

    context = QgsProcessingContext()
    context.setTemporaryFolder(str(output_dir))

    result = processing.run(
        "DataPlotly:ternaryplot",
        {
            "INPUT": vl,
            "XEXPRESSION": '"so4"',
            "YEXPRESSION": '"ca"',
            "ZEXPRESSION": '"mg"',
            "COLOR": QColor(142, 186, 217),
            "SHOW_LEGEND": True,
            "OFFLINE": False,
            "OUTPUT_HTML_FILE": "TEMPORARY_OUTPUT",
            "OUTPUT_JSON_FILE": "TEMPORARY_OUTPUT",
        },
        context=context,
        feedback=Feedback(),
    )

    with open(result["OUTPUT_JSON_FILE"]) as f:
        result_dict = json.load(f)

    trace = result_dict["data"][0]
    assert trace["type"] == "scatterternary"

    a = decode_array_1d(result_dict["data"][0]["a"])
    assert a == [98, 88, 267, 329, 319, 137, 350, 151, 203]

    b = decode_array_1d(result_dict["data"][0]["b"])
    assert b == [81.87, 22.26, 74.16, 35.05, 46.64, 126.73, 116.44, 108.25, 110.45]

    c = decode_array_1d(result_dict["data"][0]["c"])
    assert c == [72.31, 86.03, 85.26, 81.11, 131.59, 95.36, 112.88, 80.55, 78.34]
