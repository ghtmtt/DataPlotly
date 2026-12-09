"""
/***************************************************************************
 DataPlotly
                                 A QGIS plugin
 D3 Plots for QGIS
                              -------------------
        begin                : 2026-12-09
        git sha              : $Format:%H$
        copyright            : (C) 2026 by matteo ghetta
        email                : matteo.ghetta@gmail.com
 ***************************************************************************/
/***************************************************************************
 *                                                                         *
 *   This program is free software; you can redistribute it and/or modify  *
 *   it under the terms of the GNU General Public License as published by  *
 *   the Free Software Foundation; either version 2 of the License, or     *
 *   (at your option) any later version.                                   *
 *                                                                         *
 ***************************************************************************/
"""

import os

from qgis.PyQt.QtGui import QIcon

from DataPlotly.processing.dataplotly_generic_plot import DataPlotlyProcessingPlot


class DataPlotlyProcessingHistogram(DataPlotlyProcessingPlot):
    """
    Create a histogram with DataPlotly plugin
    """

    def __init__(self):
        super().__init__(plot_type="histogram")

    def name(self):
        return "histogram"

    def displayName(self):
        return "Histogram"

    def icon(self):
        return QIcon(
            os.path.join(
                os.path.dirname(__file__),
                "..",
                "core",
                "plot_types",
                "icons",
                "histogram.svg",
            )
        )

    def createInstance(self):
        return DataPlotlyProcessingHistogram()

    def initAlgorithm(self, config=None):

        # create the parameters list
        parameters = self.create_parameter_dictionary(self.plot_type)

        # loop and fill the parameters
        for param in parameters:
            self.addParameter(param)
