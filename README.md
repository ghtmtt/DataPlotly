# DataPlotly

[![QGIS.org](https://img.shields.io/badge/QGIS.org-published-green)](https://plugins.qgis.org/plugins/DataPlotly/)
[![Tests](https://github.com/ghtmtt/DataPlotly/actions/workflows/tests.yml/badge.svg)](https://github.com/ghtmtt/DataPlotly/actions/workflows/tests.yml)
[![documentation](https://github.com/ghtmtt/DataPlotly/actions/workflows/documentation.yml/badge.svg)](https://github.com/ghtmtt/DataPlotly/actions/workflows/documentation.yml)
[![Transifex 🗺](https://github.com/ghtmtt/DataPlotly/actions/workflows/transifex.yml/badge.svg)](https://github.com/ghtmtt/DataPlotly/actions/workflows/transifex.yml)

[Documentation](https://ghtmtt.github.io/DataPlotly/en/)

The DataPlotly plugin allows creation of [D3](https://d3js.org/)-like
interactive plots directly within QGIS, thanks to the [Plotly](https://plot.ly/python/)
library and its Python API.

DataPlotly makes plot creation and customization easy for every needs.

Besides all the plot and customization available, the plot is **linked** with
the QGIS map canvas:

![Plot interactions](img/plot_interaction_scatter.gif)

![Plot interactions](img/plot_interaction_box.gif)

## Usage
DataPlotly works with both QGIS 3 and QGIS 4. To use the Processing algorithms
you need to install `pandas` (if not already installed).

## Gallery

### Single Plot

Some examples of single plot type with some options. The list is far away to show all the possibilities.

#### Scatter Plot
![Plot interactions](img/plot_scatter.png)

#### Box Plot with statistics
![Plot interactions](img/plot_box.png)

#### Violin Plot
![Plot interactions](img/plot_violin.png)

#### Stacked Bar Plot
![Plot interactions](img/plot_bar_stack.png)

#### Probability Histogram
![Plot interactions](img/plot_histogram.png)

#### Pie Chart
![Plot interactions](img/plot_pie.png)

#### 2D Histogram
![Plot interactions](img/plot_2dhistogram.png)

#### Polar Plot
![Plot interactions](img/plot_polar.png)

#### Ternary Plot
![Plot interactions](img/plot_ternary.png)

#### Contour Plot
![Plot interactions](img/plot_contour.png)

### Multi Plots
DataPloty allows creation of different plot type in the same *plot canvas* but also allows the chance to separate each plot in a different canvas.

<aside class="warning">
Some plot are not compatible with overlapping or subplotting. A message will warn you when this happens.
</aside>


## Overlapped Plots
![Plot interactions](img/plot_scatter_bar.png)

## Subplots in row
![Plot interactions](img/plot_histogram_violin.png)

## Subplots in column
![Plot interactions](img/plot_scatter_histogram.png)
