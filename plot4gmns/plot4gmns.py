# -*- coding:utf-8 -*-
##############################################################
# Created Date: Sunday, December 4th 2022
# Contact Info: luoxiangyong01@gmail.com
# Author/Copyright: Mr. Xiangyong Luo
##############################################################
from pathlib import Path
import numpy as np
import pandas as pd
from typing import Union
from .network import MultiNet
from .utility_lib import generate_absolute_path, path2linux
from .func_lib import (
    extract_coordinates_by_network_mode,
    extract_coordinates_by_node_types,
    extract_coordinates_by_link_types,
    extract_coordinates_by_link_lane,
    extract_coordinates_by_link_free_speed,
    extract_coordinates_by_link_length,
    extract_coordinates_by_link_attr_distribution,
    extract_coordinates_by_poi_type,
    extract_coordinates_by_poi_attr_distribution,
    # count_demand_matrix,
    extract_coordinates_by_demand_OD)
import seaborn as sns
from matplotlib.lines import Line2D
import matplotlib.pyplot as plt
from matplotlib.axes import Axes
from matplotlib.collections import LineCollection
from matplotlib.collections import PolyCollection
import os


def _set_default_title(ax: Axes, title: str) -> None:
    """Set a default title while preserving titles on an existing figure."""
    if not ax.figure.get_suptitle() and not any(
        ax.get_title(loc=position) for position in ('left', 'center', 'right')
    ):
        ax.set_title(title, wrap=True)


def show_gmns_nodes(mnet: MultiNet,
                    fig_obj: plt = None,
                    isSave2png: bool = True,
                    output_dir: str = None) -> plt:
    """draw network nodes

    Args:
        mnet (MultiNet): MultiNet object
        fig_obj (plt): figure object (plt). If not None, will continue to draw elements on the existing figure object.
        isSave2png (bool): if True, save the figure to a png file. Defaults to True.
        output_dir (str): directory to save the figure. Defaults to None, which means the current working directory.

    Returns:
        plt: figure object with the drawn network
    """

    if output_dir is None:
        output_dir = Path.cwd()

    if not Path(output_dir).exists():
        output_dir = Path.cwd()

    if not mnet.node_loaded:
        print("No node data loaded in the MultiNet object, cannot draw network nodes.")
        return

    if fig_obj:
        # get ax from fog_obj and add more data later
        ax = fig_obj.gca()
        fig = fig_obj
    else:
        # create an empty fig and ax and add data later
        fig, ax = plt.subplots(figsize=mnet.style.figure_size, dpi=mnet.style.dpi)

    # draw network nodes
    if mnet.node_loaded:
        ax.scatter(mnet.node.x_coords,
                   mnet.node.y_coords,
                   marker=mnet.style.node_style.markers['other'],
                   c=mnet.style.node_style.colors['other'],
                   s=mnet.style.node_style.size,
                   edgecolors=mnet.style.node_style.edgecolors,
                   zorder=2)

    ax.autoscale_view()
    plt.xlabel('x_coord')
    plt.ylabel('y_coord')
    _set_default_title(ax, 'Network Nodes')
    fig.tight_layout()

    if isSave2png:
        path_figure = generate_absolute_path(file_name="network_nodes.png",
                                             folder_name=path2linux(os.path.join(output_dir, "p4g_fig_results")))
        fig.savefig(path_figure)
        print(f"The image has been saved to the designated location: {path_figure}")

    return fig


def show_gmns_links(mnet: MultiNet,
                    fig_obj: plt = None,
                    isSave2png: bool = True,
                    output_dir: str = None) -> plt:
    """draw network links

    Args:
        mnet (MultiNet): MultiNet object
        fig_obj (plt): figure object (plt). If not None, will continue to draw elements on the existing figure object.
        isSave2png (bool): if True, save the figure to a png file. Defaults to True.
        output_dir (str): directory to save the figure. Defaults to None, which means the current working directory.

    Returns:
        plt: figure object with the drawn network
    """

    if output_dir is None:
        output_dir = Path.cwd()

    if not Path(output_dir).exists():
        output_dir = Path.cwd()

    if not mnet.link_loaded:
        print("No link data loaded in the MultiNet object, cannot draw network links.")
        return

    if fig_obj:
        # get ax from fog_obj and add more data later
        ax = fig_obj.gca()
        fig = fig_obj
    else:
        # create an empty fig and ax and add data later
        fig, ax = plt.subplots(figsize=mnet.style.figure_size, dpi=mnet.style.dpi)

    # draw network links
    if mnet.link_loaded:
        ax.add_collection(
            LineCollection(mnet.link.link_coords,
                           colors=mnet.style.link_style.linecolor,
                           linewidths=mnet.style.link_style.linewidth,
                           zorder=1))

    ax.autoscale_view()
    plt.xlabel('x_coord')
    plt.ylabel('y_coord')
    _set_default_title(ax, 'Network Links')
    fig.tight_layout()

    if isSave2png:
        path_figure = generate_absolute_path(file_name="network_links.png",
                                             folder_name=path2linux(os.path.join(output_dir, "p4g_fig_results")))
        fig.savefig(path_figure)
        print(f"The image has been saved to the designated location: {path_figure}")

    return fig


def show_gmns_poi(mnet: MultiNet,
                  fig_obj: plt = None,
                  isSave2png: bool = True,
                  output_dir: str = None) -> plt:
    """draw network pois
    Args:
        mnet (MultiNet): MultiNet object
        fig_obj (plt): figure object (plt). If not None, will continue to draw elements on the existing figure object.
        isSave2png (bool): if True, save the figure to a png file. Defaults to True.
        output_dir (str): directory to save the figure. Defaults to None, which means the current working directory.
    Returns:
        plt: figure object with the drawn network
    """
    if output_dir is None:
        output_dir = Path.cwd()
    if not Path(output_dir).exists():
        output_dir = Path.cwd()

    if not mnet.POI_loaded:
        print("No POI data loaded in the MultiNet object, cannot draw network POIs.")
        return

    if fig_obj:
        # get ax from fog_obj and add more data later
        ax = fig_obj.gca()
        fig = fig_obj
    else:
        # create an empty fig and ax and add data later
        fig, ax = plt.subplots(figsize=mnet.style.figure_size, dpi=mnet.style.dpi)

    # draw network pois
    ax.add_collection(
        PolyCollection(mnet.POI.poi_coords,
                       alpha=0.7,
                       facecolors=mnet.style.poi_style.facecolor,
                       edgecolors=mnet.style.poi_style.edgecolor,
                       zorder=0))
    ax.autoscale_view()
    plt.xlabel('x_coord')
    plt.ylabel('y_coord')
    _set_default_title(ax, 'Points of Interest (POIs)')
    fig.tight_layout()
    if isSave2png:
        path_figure = generate_absolute_path(file_name="network_pois.png",
                                             folder_name=path2linux(os.path.join(output_dir, "p4g_fig_results")))
        fig.savefig(path_figure)
        print(f"The image has been saved to the designated location: {path_figure}")
    return fig


def show_gmns_zones(mnet: MultiNet,
                    fig_obj: plt = None,
                    isSave2png: bool = True,
                    output_dir: str = None) -> plt:
    """draw network zones
    Args:
        mnet (MultiNet): MultiNet object
        fig_obj (plt): figure object (plt). If not None, will continue to draw elements on the existing figure object.
        isSave2png (bool): if True, save the figure to a png file. Defaults to True.
        output_dir (str): directory to save the figure. Defaults to None, which means the current working directory.
    Returns:
        plt: figure object with the drawn network
    """
    if output_dir is None:
        output_dir = Path.cwd()
    if not Path(output_dir).exists():
        output_dir = Path.cwd()

    if not mnet.zone_loaded:
        print("No zone data loaded in the MultiNet object, cannot draw network zones.")
        return

    if fig_obj:
        # get ax from fog_obj and add more data later
        ax = fig_obj.gca()
        fig = fig_obj
    else:
        # create an empty fig and ax and add data later
        fig, ax = plt.subplots(figsize=mnet.style.figure_size, dpi=mnet.style.dpi)

    # draw network zones
    ax.add_collection(
        PolyCollection(mnet.zone.zone_coords,
                       alpha=0.7,
                       facecolors=mnet.style.zone_style.facecolor,
                       edgecolors=mnet.style.zone_style.edgecolor,
                       zorder=0))
    ax.autoscale_view()
    plt.xlabel('x_coord')
    plt.ylabel('y_coord')
    _set_default_title(ax, 'Network Zones')
    fig.tight_layout()
    if isSave2png:
        path_figure = generate_absolute_path(file_name="network_zones.png",
                                             folder_name=path2linux(os.path.join(output_dir, "p4g_fig_results")))
        fig.savefig(path_figure)
        print(f"The image has been saved to the designated location: {path_figure}")
    return fig


def show_gmns_location(mnet: MultiNet,
                       fig_obj: plt = None,
                       isSave2png: bool = True,
                       output_dir: str = None) -> plt:
    """draw network locations
    Args:
        mnet (MultiNet): MultiNet object
        fig_obj (plt): figure object (plt). If not None, will continue to draw elements on the existing figure object.
        isSave2png (bool): if True, save the figure to a png file. Defaults to True.
        output_dir (str): directory to save the figure. Defaults to None, which means the current working directory.
    Returns:
        plt: figure object with the drawn network
    """
    if output_dir is None:
        output_dir = Path.cwd()
    if not Path(output_dir).exists():
        output_dir = Path.cwd()

    if not mnet.location_loaded:
        print(
            "No location data loaded in the MultiNet object, cannot draw network locations.")
        return

    if fig_obj:
        # get ax from fog_obj and add more data later
        ax = fig_obj.gca()
        fig = fig_obj
    else:
        # create an empty fig and ax and add data later
        fig, ax = plt.subplots(figsize=mnet.style.figure_size, dpi=mnet.style.dpi)

    location_style = mnet.style.location_style
    if mnet.location.location_coords is None:
        ax.scatter(mnet.location.x_coords,
                   mnet.location.y_coords,
                   alpha=0.7,
                   facecolors=location_style.facecolor,
                   edgecolors=location_style.edgecolor,
                   zorder=0)
    else:
        ax.add_collection(
            PolyCollection(mnet.location.location_coords,
                           alpha=0.7,
                           facecolors=location_style.facecolor,
                           edgecolors=location_style.edgecolor,
                           zorder=0))

    ax.autoscale_view()
    plt.xlabel('x_coord')
    plt.ylabel('y_coord')
    _set_default_title(ax, 'Network Locations')
    fig.tight_layout()
    if isSave2png:
        path_figure = generate_absolute_path(file_name="network_locations.png",
                                             folder_name=path2linux(os.path.join(output_dir, "p4g_fig_results")))
        fig.savefig(path_figure)
        print(f"The image has been saved to the designated location: {path_figure}")
    return fig


def show_gmns_geometries(mnet: MultiNet,
                         fig_obj: plt = None,
                         isSave2png: bool = True,
                         output_dir: str = None) -> plt:
    """draw network geometries
    Args:
        mnet (MultiNet): MultiNet object
        fig_obj (plt): figure object (plt). If not None, will continue to draw elements on the existing figure object.
        isSave2png (bool): if True, save the figure to a png file. Defaults to True.
        output_dir (str): directory to save the figure. Defaults to None, which means the current working directory.
    Returns:
        plt: figure object with the drawn network
    """
    if output_dir is None:
        output_dir = Path.cwd()
    if not Path(output_dir).exists():
        output_dir = Path.cwd()

    if not mnet.geometry_loaded:
        print("No geometry data loaded in the MultiNet object, cannot draw network geometries.")
        return

    if fig_obj:
        # get ax from fog_obj and add more data later
        ax = fig_obj.gca()
        fig = fig_obj
    else:
        # create an empty fig and ax and add data later
        fig, ax = plt.subplots(figsize=mnet.style.figure_size, dpi=mnet.style.dpi)

    # draw network geometries
    ax.add_collection(
        PolyCollection(mnet.geometry.geometry_coords,
                       alpha=0.7,
                       facecolors='none',
                       edgecolors=mnet.style.geometry_style.linecolor,
                       linewidths=mnet.style.geometry_style.linewidth,
                       zorder=0))

    ax.autoscale_view()
    plt.xlabel('x_coord')
    plt.ylabel('y_coord')
    _set_default_title(ax, 'Network Geometry')
    fig.tight_layout()
    if isSave2png:
        path_figure = generate_absolute_path(file_name="network_geometries.png",
                                             folder_name=path2linux(os.path.join(output_dir, "p4g_fig_results")))
        fig.savefig(path_figure)
        print(f"The image has been saved to the designated location: {path_figure}")
    return fig


def show_gmns_movements(mnet: MultiNet,
                        fig_obj: plt = None,
                        isSave2png: bool = True,
                        output_dir: str = None) -> plt:
    """draw network movements
    Args:
        mnet (MultiNet): MultiNet object
        fig_obj (plt): figure object (plt). If not None, will continue to draw elements on the existing figure object.
        isSave2png (bool): if True, save the figure to a png file. Defaults to True.
        output_dir (str): directory to save the figure. Defaults to None, which means the current working directory.
    Returns:
        plt: figure object with the drawn network
    """
    if output_dir is None:
        output_dir = Path.cwd()
    if not Path(output_dir).exists():
        output_dir = Path.cwd()

    if not mnet.movement_loaded:
        print("No movement data loaded in the MultiNet object, cannot draw network movements.")
        return

    if fig_obj:
        # get ax from fog_obj and add more data later
        ax = fig_obj.gca()
        fig = fig_obj
    else:
        # create an empty fig and ax and add data later
        fig, ax = plt.subplots(figsize=mnet.style.figure_size, dpi=mnet.style.dpi)

    # draw network movements
    ax.add_collection(
        LineCollection(mnet.movement.movement_coords,
                       colors=mnet.style.movement_style.linecolor,
                       linewidths=mnet.style.movement_style.linewidth,
                       zorder=1))

    ax.autoscale_view()
    plt.xlabel('x_coord')
    plt.ylabel('y_coord')
    _set_default_title(ax, 'Network Movements')
    fig.tight_layout()
    if isSave2png:
        path_figure = generate_absolute_path(file_name="network_movements.png",
                                             folder_name=path2linux(os.path.join(output_dir, "p4g_fig_results")))
        fig.savefig(path_figure)
        print(f"The image has been saved to the designated location: {path_figure}")
    return fig


def show_gmns_lanes(mnet: MultiNet,
                    fig_obj: plt = None,
                    isSave2png: bool = True,
                    output_dir: str = None) -> plt:
    """draw network lanes
    Args:
        mnet (MultiNet): MultiNet object
        fig_obj (plt): figure object (plt). If not None, will continue to draw elements on the existing figure object.
        isSave2png (bool): if True, save the figure to a png file. Defaults to True.
        output_dir (str): directory to save the figure. Defaults to None, which means the current working directory.
    Returns:
        plt: figure object with the drawn network
    """
    if output_dir is None:
        output_dir = Path.cwd()
    if not Path(output_dir).exists():
        output_dir = Path.cwd()

    if not mnet.lane_loaded:
        print("No lane data loaded in the MultiNet object, cannot draw network lanes.")
        return

    if fig_obj:
        # get ax from fog_obj and add more data later
        ax = fig_obj.gca()
        fig = fig_obj
    else:
        # create an empty fig and ax and add data later
        fig, ax = plt.subplots(figsize=mnet.style.figure_size, dpi=mnet.style.dpi)

    # draw network lanes
    ax.add_collection(
        LineCollection(mnet.lane.lane_coords,
                       colors=mnet.style.lane_style.linecolor,
                       linewidths=mnet.style.lane_style.linewidth,
                       zorder=1))

    ax.autoscale_view()
    plt.xlabel('x_coord')
    plt.ylabel('y_coord')
    _set_default_title(ax, 'Network Lanes')
    fig.tight_layout()
    if isSave2png:
        path_figure = generate_absolute_path(file_name="network_lanes.png",
                                             folder_name=path2linux(os.path.join(output_dir, "p4g_fig_results")))
        fig.savefig(path_figure)
        print(f"The image has been saved to the designated location: {path_figure}")
    return fig


def show_network_by_modes(mnet: MultiNet,
                          modes: list = None,
                          fig_obj: plt = None,
                          isSave2png: bool = True,
                          output_dir: str = None) -> plt:
    """draw network links of different modes

    Args:
        mnet (MultiNet): MultiNet object
        modes (list): list of network modes to display. Defaults to ['all'].
        fig_obj (plt): figure object (plt). If not None, will continue to draw elements on the existing figure object.
        isSave2png (bool): if True, save the figure to a png file. Defaults to True.
        output_dir (str): directory to save the figure. Defaults to None, which means the current working directory.

    Returns:
        plt: figure object with the drawn network, or None if no links match.
    """

    if modes is None:
        modes = ['all']

    if output_dir is None:
        output_dir = Path.cwd()

    if not Path(output_dir).exists():
        output_dir = Path.cwd()

    if not mnet.link_loaded:
        print("Skipping network by mode. Load a valid link.csv first.")
        return

    try:
        extract_coordinates_by_network_mode(mnet, modes)
    except (KeyError, ValueError) as error:
        print(f"Skipping network by mode. {error}")
        return

    if fig_obj:
        # get ax from fog_obj and add more data later
        ax = fig_obj.gca()
        fig = fig_obj
    else:
        # create an empty fig and ax and add data later
        fig, ax = plt.subplots(figsize=mnet.style.figure_size, dpi=mnet.style.dpi)

    # draw network nodes
    if mnet.node_loaded:
        ax.scatter(mnet.node.x_coords,
                   mnet.node.y_coords,
                   marker=mnet.style.node_style.markers['other'],
                   c=mnet.style.node_style.colors['other'],
                   s=mnet.style.node_style.size,
                   edgecolors=mnet.style.node_style.edgecolors,
                   zorder=2)

    # draw network links
    if mnet.link_loaded:
        ax.add_collection(
            LineCollection(mnet.link.link_coords,
                           colors=mnet.style.link_style.linecolor,
                           linewidths=mnet.style.link_style.linewidth,
                           zorder=1))

    # draw network pois
    if mnet.POI_loaded:
        ax.add_collection(
            PolyCollection(mnet.POI.poi_coords,
                           alpha=0.7,
                           facecolors=mnet.style.poi_style.facecolor,
                           edgecolors=mnet.style.poi_style.edgecolor,
                           zorder=0))

    ax.autoscale_view()
    plt.xlabel('x_coord')
    plt.ylabel('y_coord')
    mode_label = 'all' if 'all' in modes else ', '.join(map(str, modes))
    _set_default_title(ax, f"Network Links by Travel Mode ({mode_label})")
    fig.tight_layout()

    if isSave2png:
        path_figure = generate_absolute_path(file_name="network_by_mode.png",
                                             folder_name=path2linux(os.path.join(output_dir, "p4g_fig_results")))
        fig.savefig(path_figure)
        print(f"The image has been saved to the designated location: {path_figure}")

    return fig


def show_network_by_node_types(mnet: MultiNet,
                               ctrl_type: list,
                               fig_obj: plt = None,
                               isSave2png: bool = True,
                               output_dir: str = None) -> plt:
    """draw network nodes according to specified node types

    Args:
        mnet (MultiNet): MultiNet object
        ctrl_type (list): list of network node types to display.
        fig_obj (plt): figure object (plt). If not None, will continue to draw elements on the existing figure object.
        isSave2png (bool): if True, save the figure to a png file. Defaults to True.
        output_dir (str): directory to save the figure. Defaults to None, which means the current working directory.

    Returns:
        plt: figure object with the drawn network, or None if no nodes match.
    """

    if output_dir is None:
        output_dir = Path.cwd()

    if not Path(output_dir).exists():
        output_dir = Path.cwd()

    if not mnet.node_loaded:
        print("ValueError: Node layer is not loaded in the MultiNet object. "
              "Please load the node layer before calling this function.")
        return

    if isinstance(ctrl_type, str):
        ctrl_type_ = [ctrl_type]
    elif isinstance(ctrl_type, list):
        ctrl_type_ = ctrl_type
    else:
        raise Exception("TypeError: str or list is expected ")

    try:
        extract_coordinates_by_node_types(mnet, ctrl_type_)
    except ValueError as error:
        print(f"Skipping network by node type. {error}")
        return

    if fig_obj:
        # get ax from fog_obj and add more data later
        ax = fig_obj.gca()
        fig = fig_obj
    else:
        # create an empty fig and ax and add data later
        fig, ax = plt.subplots(figsize=mnet.style.figure_size, dpi=mnet.style.dpi)

    # draw network nodes
    if mnet.node_loaded:
        node_style = mnet.style.node_style
        default_marker = node_style.markers.get('other', 'o')
        default_color = node_style.colors.get('other', 'black')
        for node_type, x_coords, y_coords in zip(ctrl_type_, mnet.node.x_coords, mnet.node.y_coords):
            if x_coords:
                ax.scatter(x_coords,
                           y_coords,
                           marker=node_style.markers.get(node_type, default_marker),
                           c=node_style.colors.get(node_type, default_color),
                           s=node_style.size,
                           edgecolors=node_style.edgecolors,
                           zorder=2)

    # draw network links
    if mnet.link_loaded:
        ax.add_collection(
            LineCollection(mnet.link.link_coords,
                           colors=mnet.style.link_style.linecolor,
                           linewidths=mnet.style.link_style.linewidth,
                           zorder=1))

    # draw network pois
    if mnet.POI_loaded:
        ax.add_collection(
            PolyCollection(mnet.POI.poi_coords,
                           alpha=0.7,
                           facecolors=mnet.style.poi_style.facecolor,
                           edgecolors=mnet.style.poi_style.edgecolor,
                           zorder=0))

    ax.autoscale_view()
    plt.xlabel('x_coord')
    plt.ylabel('y_coord')
    type_label = ', '.join(map(str, ctrl_type_))
    _set_default_title(ax, f'Network Nodes by Control Type ({type_label})')
    fig.tight_layout()

    if isSave2png:
        path_figure = generate_absolute_path(file_name="network_by_node_type.png",
                                             folder_name=path2linux(os.path.join(output_dir, "p4g_fig_results")))
        fig.savefig(path_figure, dpi=mnet.style.dpi)
        print(f"Successfully save figure to {path_figure}")

    return fig


def show_network_by_link_types(mnet: MultiNet,
                               link_types: list,
                               fig_obj: plt = None,
                               isSave2png: bool = True,
                               output_dir: str = None) -> plt:
    """Draw network links with the specified road types.
    Args:
        mnet (MultiNet): MultiNet object
        link_types (list): list of network link types to display
        fig_obj (plt): figure object (plt). If not None, will continue to draw elements on the existing figure object.
        isSave2png (bool): if True, save the figure to a png file. Defaults to True.
        output_dir (str): directory to save the figure. Defaults to None, which means the current working directory.

    Returns:
        plt: figure object with the drawn network
    """

    if output_dir is None:
        output_dir = Path.cwd()
    if not Path(output_dir).exists():
        output_dir = Path.cwd()

    if not mnet.link_loaded:
        print("ValueError: Link layer is not loaded in the MultiNet object. "
              "Please load the link layer before calling this function.")
        return

    if isinstance(link_types, str):
        link_types_ = [link_types]
    elif isinstance(link_types, list):
        link_types_ = link_types
    else:
        raise Exception("TypeError: str or list is expected ")

    try:
        extract_coordinates_by_link_types(mnet, link_types_)
    except Exception as e:
        print(f"Error occurred while extracting coordinates by link types: {e}")
        return

    if fig_obj:
        # get ax from fog_obj and add more data later
        ax = fig_obj.gca()
        fig = fig_obj
    else:
        # create an empty fig and ax and add data later
        fig, ax = plt.subplots(figsize=mnet.style.figure_size, dpi=mnet.style.dpi)

    # draw network nodes
    if mnet.node_loaded:
        ax.scatter(mnet.node.x_coords,
                   mnet.node.y_coords,
                   marker=mnet.style.node_style.markers['other'],
                   c=mnet.style.node_style.colors['other'],
                   s=mnet.style.node_style.size,
                   edgecolors=mnet.style.node_style.edgecolors,
                   zorder=2)

    # draw network links
    if mnet.link_loaded:
        ax.add_collection(
            LineCollection(mnet.link.link_coords,
                           colors=mnet.style.link_style.linecolor,
                           linewidths=mnet.style.link_style.linewidth,
                           zorder=1))

    # draw network pois
    if mnet.POI_loaded:
        ax.add_collection(
            PolyCollection(mnet.POI.poi_coords,
                           alpha=0.7,
                           facecolors=mnet.style.poi_style.facecolor,
                           edgecolors=mnet.style.poi_style.edgecolor,
                           zorder=0))

    ax.autoscale_view()
    plt.xlabel('x_coord')
    plt.ylabel('y_coord')
    type_label = ', '.join(map(str, link_types_))
    _set_default_title(ax, f'Network Links by Type ({type_label})')
    fig.tight_layout()

    if isSave2png:
        path_figure = generate_absolute_path(
            file_name="network_by_link_type.png",
            folder_name=path2linux(os.path.join(output_dir, "p4g_fig_results")))
        fig.savefig(path_figure)
        print(f"The image has been saved to the designated location: {path_figure}")

    return fig


def show_network_by_link_lanes(mnet: MultiNet,
                               min_lanes: int,
                               max_lanes: int,
                               fig_obj: plt = None,
                               isSave2png: bool = True,
                               output_dir: str = None) -> plt:
    """draw network links according to specified link lane number
    Args:
        mnet (MultiNet): MultiNet object
        min_lanes (int): Minimum number of lanes to display
        max_lanes (int): Maximum number of lanes to display
        fig_obj (plt): Figure object to draw on
        isSave2png (bool): Whether to save the figure as a PNG
        output_dir (str): Directory to save the figure

    Returns:
        plt: Figure object with the drawn network
    """

    if output_dir is None:
        output_dir = Path.cwd()
    if not Path(output_dir).exists():
        output_dir = Path.cwd()

    if not mnet.link_loaded:
        print("ValueError: Link layer is not loaded in the MultiNet object. "
              "Please load the link layer before calling this function.")
        return

    if min_lanes > max_lanes:
        print("ValueError: 'min_lanes' should not less than 'max_lanes' ")

    extract_coordinates_by_link_lane(mnet, (min_lanes, max_lanes))

    if fig_obj:
        # get ax from fog_obj and add more data later
        ax = fig_obj.gca()
        fig = fig_obj
    else:
        # create an empty fig and ax and add data later
        fig, ax = plt.subplots(figsize=mnet.style.figure_size, dpi=mnet.style.dpi)

    # draw network nodes
    if mnet.node_loaded:
        ax.scatter(mnet.node.x_coords,
                   mnet.node.y_coords,
                   marker=mnet.style.node_style.markers['other'],
                   c=mnet.style.node_style.colors['other'],
                   s=mnet.style.node_style.size,
                   edgecolors=mnet.style.node_style.edgecolors,
                   zorder=2)

    # draw network links
    if mnet.link_loaded:
        ax.add_collection(
            LineCollection(mnet.link.link_coords,
                           colors=mnet.style.link_style.linecolor,
                           linewidths=mnet.style.link_style.linewidth,
                           zorder=1))

    # draw network pois
    if mnet.POI_loaded:
        ax.add_collection(
            PolyCollection(mnet.POI.poi_coords,
                           alpha=0.7,
                           facecolors=mnet.style.poi_style.facecolor,
                           edgecolors=mnet.style.poi_style.edgecolor,
                           zorder=0))

    ax.autoscale_view()
    plt.xlabel('x_coord')
    plt.ylabel('y_coord')
    _set_default_title(ax, f'Network Links with {min_lanes} to {max_lanes} Lanes')
    fig.tight_layout()

    if isSave2png:
        path_figure = generate_absolute_path(
            file_name="network_by_link_lane.png",
            folder_name=path2linux(os.path.join(output_dir, "p4g_fig_results")))
        fig.savefig(path_figure)
        print(f"The image has been saved to the designated location: {path_figure}")

    return fig


def show_network_by_link_free_speed(mnet: MultiNet,
                                    min_free_speed: int,
                                    max_free_speed: int,
                                    fig_obj: plt = None,
                                    isSave2png: bool = True,
                                    output_dir: str = None) -> plt:
    """draw network links according to specified link free speed

    Args:
        mnet (MultiNet): MultiNet object
        min_free_speed (int): Minimum free speed of links to display
        max_free_speed (int): Maximum free speed of links to display
        fig_obj (plt): Figure object to draw on
        isSave2png (bool): Whether to save the figure as a PNG
        output_dir (str): Directory to save the figure

    Returns:
        plt: Figure object with the drawn network
    """

    if output_dir is None:
        output_dir = Path.cwd()
    if not Path(output_dir).exists():
        output_dir = Path.cwd()

    if not mnet.link_loaded:
        print("ValueError: Link layer is not loaded in the MultiNet object. "
              "Please load the link layer before calling this function.")
        return

    if min_free_speed > max_free_speed:
        print("ValueError: 'min_lanes' should not less than 'max_lanes' ")
    extract_coordinates_by_link_free_speed(
        mnet, (min_free_speed, max_free_speed))

    if fig_obj:
        # get ax from fog_obj and add more data later
        ax = fig_obj.gca()
        fig = fig_obj
    else:
        # create an empty fig and ax and add data later
        fig, ax = plt.subplots(figsize=mnet.style.figure_size, dpi=mnet.style.dpi)

    # draw network nodes
    if mnet.node_loaded:
        ax.scatter(mnet.node.x_coords,
                   mnet.node.y_coords,
                   marker=mnet.style.node_style.markers['other'],
                   c=mnet.style.node_style.colors['other'],
                   s=mnet.style.node_style.size,
                   edgecolors=mnet.style.node_style.edgecolors,
                   zorder=2)

    # draw network links
    if mnet.link_loaded:
        ax.add_collection(
            LineCollection(mnet.link.link_coords,
                           colors=mnet.style.link_style.linecolor,
                           linewidths=mnet.style.link_style.linewidth,
                           zorder=1))

    # draw network pois
    if mnet.POI_loaded:
        ax.add_collection(
            PolyCollection(mnet.POI.poi_coords,
                           alpha=0.7,
                           facecolors=mnet.style.poi_style.facecolor,
                           edgecolors=mnet.style.poi_style.edgecolor,
                           zorder=0))

    ax.autoscale_view()
    plt.xlabel('x_coord')
    plt.ylabel('y_coord')
    _set_default_title(
        ax, f'Network Links by Free Speed ({min_free_speed} to {max_free_speed})'
    )
    fig.tight_layout()

    if isSave2png:
        path_figure = generate_absolute_path(
            file_name="network_by_link_free_speed.png",
            folder_name=path2linux(os.path.join(output_dir, "p4g_fig_results")))
        fig.savefig(path_figure)
        print(f"The image has been saved to the designated location: {path_figure}")

    return fig


def show_network_by_link_length(mnet: MultiNet,
                                min_length: int,
                                max_length: int,
                                fig_obj: plt = None,
                                isSave2png: bool = True,
                                output_dir: str = None) -> plt:
    """Draw network links within the specified length range.
    Args:
        mnet (MultiNet): MultiNet object
        min_length (int): Minimum length of links to display
        max_length (int): Maximum length of links to display
        fig_obj (plt): Figure object to draw on
        isSave2png (bool): Whether to save the figure as a PNG
        output_dir (str): Directory to save the figure

    Returns:
        plt: Figure object with the drawn network
    """

    if output_dir is None:
        output_dir = Path.cwd()
    if not Path(output_dir).exists():
        output_dir = Path.cwd()

    if not mnet.link_loaded:
        print("ValueError: Link layer is not loaded in the MultiNet object. "
              "Please load the link layer before calling this function.")
        return

    if min_length > max_length:
        print("ValueError: 'min_lanes' should not less than 'max_lanes' ")
    extract_coordinates_by_link_length(mnet, (min_length, max_length))

    if fig_obj:
        # get ax from fog_obj and add more data later
        ax = fig_obj.gca()
        fig = fig_obj
    else:
        # create an empty fig and ax and add data later
        fig, ax = plt.subplots(figsize=mnet.style.figure_size, dpi=mnet.style.dpi)

    # draw network nodes
    if mnet.node_loaded:
        ax.scatter(mnet.node.x_coords,
                   mnet.node.y_coords,
                   marker=mnet.style.node_style.markers['other'],
                   c=mnet.style.node_style.colors['other'],
                   s=mnet.style.node_style.size,
                   edgecolors=mnet.style.node_style.edgecolors,
                   zorder=2)

    # draw network links
    if mnet.link_loaded:
        ax.add_collection(
            LineCollection(mnet.link.link_coords,
                           colors=mnet.style.link_style.linecolor,
                           linewidths=mnet.style.link_style.linewidth,
                           zorder=1))

    # draw network pois
    if mnet.POI_loaded:
        ax.add_collection(
            PolyCollection(mnet.POI.poi_coords,
                           alpha=0.7,
                           facecolors=mnet.style.poi_style.facecolor,
                           edgecolors=mnet.style.poi_style.edgecolor,
                           zorder=0))
    ax.autoscale_view()
    plt.xlabel('x_coord')
    plt.ylabel('y_coord')
    _set_default_title(ax, f'Network Links by Length ({min_length} to {max_length})')
    fig.tight_layout()

    if isSave2png:
        path_figure = generate_absolute_path(
            file_name="network_by_link_length.png",
            folder_name=path2linux(os.path.join(output_dir, "p4g_fig_results")))
        fig.savefig(path_figure)
        print(f"The image has been saved to the designated location: {path_figure}")

    return fig


def show_network_by_link_lane_distribution(mnet: MultiNet,
                                           fig_obj: plt = None,
                                           isSave2png: bool = True,
                                           output_dir: str = None) -> plt:
    """draw network links according to the distribution of number of link lanes

    Args:
        mnet (MultiNet): MultiNet object
        fig_obj (plt): figure object (plt). If not None, will continue to draw elements on the existing figure object.
        isSave2png (bool): if True, save the figure to a png file. Defaults to True.
        output_dir (str): directory to save the figure. Defaults to None, which means the current working directory.

    Returns:
        plt: figure object with the drawn network, or None if no usable lane counts exist.
    """

    if output_dir is None:
        output_dir = Path.cwd()
    if not Path(output_dir).exists():
        output_dir = Path.cwd()

    if not mnet.link_loaded:
        print("ValueError: Link layer is not loaded in the MultiNet object. "
              "Please load the link layer before calling this function.")
        return
    try:
        extract_coordinates_by_link_attr_distribution(mnet, 'lanes')
    except ValueError as error:
        print(f"Skipping link lane distribution. {error}")
        return

    if fig_obj:
        # get ax from fog_obj and add more data later
        ax = fig_obj.gca()
        fig = fig_obj
    else:
        # create an empty fig and ax and add data later
        fig, ax = plt.subplots(figsize=mnet.style.figure_size, dpi=mnet.style.dpi)

    # draw network nodes
    if mnet.node_loaded:
        ax.scatter(mnet.node.x_coords,
                   mnet.node.y_coords,
                   marker=mnet.style.node_style.markers['other'],
                   c=mnet.style.node_style.colors['other'],
                   s=mnet.style.node_style.size,
                   edgecolors=mnet.style.node_style.edgecolors,
                   zorder=2)

    # draw network links
    if mnet.link_loaded:
        max_v, min_v = max(mnet.link.attr_distribution), min(mnet.link.attr_distribution)
        line_widths = np.array(mnet.link.attr_distribution) / (max_v or 1) * 4.5 + 0.5
        ax.add_collection(
            LineCollection(mnet.link.link_coords,
                           colors=mnet.style.link_style.linecolor,
                           linewidths=line_widths,
                           zorder=1))

    # draw network pois
    if mnet.POI_loaded:
        ax.add_collection(
            PolyCollection(mnet.POI.poi_coords,
                           alpha=0.7,
                           facecolors=mnet.style.poi_style.facecolor,
                           edgecolors=mnet.style.poi_style.edgecolor,
                           zorder=0))

    # add legend
    proxies = [
        Line2D([0, 1], [0, 1], color=mnet.style.link_style.linecolor, linewidth=line_widths.min()),
        Line2D([0, 1], [0, 1], color=mnet.style.link_style.linecolor, linewidth=line_widths.max()),
    ]
    ax.legend(proxies, ['%s:%.4f' % ('lanes', min_v), '%s:%.4f' % ('lanes', max_v)], loc='upper right')
    ax.autoscale_view()
    plt.xlabel('x_coord')
    plt.ylabel('y_coord')
    _set_default_title(ax, 'Link Lane Count Distribution')
    fig.tight_layout()

    if isSave2png:
        path_figure = generate_absolute_path(
            file_name="network_by_link_lane_distribution.png",
            folder_name=path2linux(os.path.join(output_dir, "p4g_fig_results")))
        fig.savefig(path_figure)
        print(f"The image has been saved to the designated location: {path_figure}")

    return fig


def show_network_by_link_free_speed_distribution(mnet: MultiNet,
                                                 fig_obj: plt = None,
                                                 isSave2png: bool = True,
                                                 output_dir: str = None) -> plt:
    """draw network links according to the distribution of link free speed

    Args:
        mnet (MultiNet): MultiNet object
        fig_obj (plt): figure object (plt). If not None, will continue to draw elements on the existing figure object.
        isSave2png (bool): if True, save the figure to a png file. Defaults to True.
        output_dir (str): directory to save the figure. Defaults to None, which means the current working directory.

    Returns:
        plt: figure object with the drawn network, or None if no usable free speeds exist.
    """
    if output_dir is None:
        output_dir = Path.cwd()
    if not Path(output_dir).exists():
        output_dir = Path.cwd()

    if not mnet.link_loaded:
        print("ValueError: Link layer is not loaded in the MultiNet object. "
              "Please load the link layer before calling this function.")
        return
    try:
        extract_coordinates_by_link_attr_distribution(mnet, 'free_speed')
    except ValueError as error:
        print(f"Skipping link free speed distribution. {error}")
        return

    if fig_obj:
        # get ax from fog_obj and add more data later
        ax = fig_obj.gca()
        fig = fig_obj
    else:
        # create an empty fig and ax and add data later
        fig, ax = plt.subplots(figsize=mnet.style.figure_size, dpi=mnet.style.dpi)

    # draw network nodes
    if mnet.node_loaded:
        ax.scatter(mnet.node.x_coords,
                   mnet.node.y_coords,
                   marker=mnet.style.node_style.markers['other'],
                   c=mnet.style.node_style.colors['other'],
                   s=mnet.style.node_style.size,
                   edgecolors=mnet.style.node_style.edgecolors,
                   zorder=2)

    # draw network links
    if mnet.link_loaded:
        max_v, min_v = max(mnet.link.attr_distribution), min(mnet.link.attr_distribution)
        line_widths = np.array(mnet.link.attr_distribution) / (max_v or 1) * 4.5 + 0.5
        ax.add_collection(
            LineCollection(mnet.link.link_coords,
                           colors=mnet.style.link_style.linecolor,
                           linewidths=line_widths,
                           zorder=1))

    # draw network pois
    if mnet.POI_loaded:
        ax.add_collection(
            PolyCollection(mnet.POI.poi_coords,
                           alpha=0.7,
                           facecolors=mnet.style.poi_style.facecolor,
                           edgecolors=mnet.style.poi_style.edgecolor,
                           zorder=0))

    # add legend
    proxies = [
        Line2D([0, 1], [0, 1], color=mnet.style.link_style.linecolor, linewidth=line_widths.min()),
        Line2D([0, 1], [0, 1], color=mnet.style.link_style.linecolor, linewidth=line_widths.max()),
    ]
    ax.legend(proxies, ['%s:%.4f' % ('free speed', min_v), '%s:%.4f' % ('free speed', max_v)], loc='upper right')
    ax.autoscale_view()
    plt.xlabel('x_coord')
    plt.ylabel('y_coord')
    _set_default_title(ax, 'Link Free Speed Distribution')
    fig.tight_layout()

    if isSave2png:
        path_figure = generate_absolute_path(
            file_name="network_by_link_free_speed_distribution.png",
            folder_name=path2linux(os.path.join(output_dir, "p4g_fig_results")))
        fig.savefig(path_figure)
        print(f"The image has been saved to the designated location: {path_figure}")

    return fig


def show_network_by_link_capacity_distribution(mnet: MultiNet,
                                               fig_obj: plt = None,
                                               isSave2png: bool = True,
                                               output_dir: str = None) -> plt:
    """draw network links according to the distribution of link capacity

    Args:
        mnet (MultiNet): MultiNet object
        fig_obj (plt): figure object (plt). If not None, will continue to draw elements on the existing figure object.
        isSave2png (bool): if True, save the figure to a png file. Defaults to True.
        output_dir (str): directory to save the figure. Defaults to None, which means the current working directory.

    Returns:
        plt: figure object with the drawn network, or None if no usable capacities exist.
    """
    if output_dir is None:
        output_dir = Path.cwd()
    if not Path(output_dir).exists():
        output_dir = Path.cwd()

    if not mnet.link_loaded:
        print("ValueError: Link layer is not loaded in the MultiNet object. "
              "Please load the link layer before calling this function.")
        return

    try:
        extract_coordinates_by_link_attr_distribution(mnet, 'capacity')
    except ValueError as error:
        print(f"Skipping link capacity distribution. {error}")
        return

    if fig_obj:
        # get ax from fog_obj and add more data later
        ax = fig_obj.gca()
        fig = fig_obj
    else:
        # create an empty fig and ax and add data later
        fig, ax = plt.subplots(figsize=mnet.style.figure_size, dpi=mnet.style.dpi)

    # draw network nodes
    if mnet.node_loaded:
        ax.scatter(mnet.node.x_coords,
                   mnet.node.y_coords,
                   marker=mnet.style.node_style.markers['other'],
                   c=mnet.style.node_style.colors['other'],
                   s=mnet.style.node_style.size,
                   edgecolors=mnet.style.node_style.edgecolors,
                   zorder=2)

    # draw network links
    if mnet.link_loaded:
        max_v, min_v = max(mnet.link.attr_distribution), min(mnet.link.attr_distribution)
        line_widths = np.array(mnet.link.attr_distribution) / (max_v or 1) * 4.5 + 0.5
        ax.add_collection(
            LineCollection(mnet.link.link_coords,
                           colors=mnet.style.link_style.linecolor,
                           linewidths=line_widths,
                           zorder=1))

    # draw network pois
    if mnet.POI_loaded:
        ax.add_collection(
            PolyCollection(mnet.POI.poi_coords,
                           alpha=0.7,
                           facecolors=mnet.style.poi_style.facecolor,
                           edgecolors=mnet.style.poi_style.edgecolor,
                           zorder=0))

    # add legend
    proxies = [
        Line2D([0, 1], [0, 1], color=mnet.style.link_style.linecolor, linewidth=line_widths.min()),
        Line2D([0, 1], [0, 1], color=mnet.style.link_style.linecolor, linewidth=line_widths.max()),
    ]
    ax.legend(proxies, ['%s:%.4f' % ('capacity', min_v), '%s:%.4f' % ('capacity', max_v)], loc='upper right')
    ax.autoscale_view()
    plt.xlabel('x_coord')
    plt.ylabel('y_coord')
    _set_default_title(ax, 'Link Capacity Distribution')
    fig.tight_layout()

    if isSave2png:
        path_figure = generate_absolute_path(
            file_name="network_by_link_capacity_distribution.png",
            folder_name=path2linux(os.path.join(output_dir, "p4g_fig_results")))
        fig.savefig(path_figure)
        print(f"The image has been saved to the designated location: {path_figure}")

    return fig


def show_network_by_poi_types(mnet: MultiNet,
                              poi_type: Union[str, list],
                              fig_obj: plt = None,
                              isSave2png: bool = True,
                              output_dir: str = None) -> plt:
    """draw network according to the specified POI types

    Args:
        mnet (MultiNet): MultiNet object
        poi_type (Union[str, list]): POI type or list of POI types to display.
        fig_obj (plt): figure object (plt). If not None, will continue to draw elements on the existing figure object.
        isSave2png (bool): if True, save the figure to a png file. Defaults to True.
        output_dir (str): directory to save the figure. Defaults to None, which means the current working directory.

    Returns:
        plt: figure object with the drawn network
    """

    if output_dir is None:
        output_dir = Path.cwd()
    if not Path(output_dir).exists():
        output_dir = Path.cwd()

    if isinstance(poi_type, str):
        poi_type_ = [poi_type]
    elif isinstance(poi_type, list):
        poi_type_ = poi_type
    else:
        raise Exception("TypeError: str or list is expected ")

    if not mnet.POI_loaded:
        print("ValueError: POI layer is not loaded in the MultiNet object. "
              "Please load the POI layer before calling this function.")
        return

    extract_coordinates_by_poi_type(mnet=mnet, poi_type=poi_type_)

    if fig_obj:
        # get ax from fog_obj and add more data later
        ax = fig_obj.gca()
        fig = fig_obj
    else:
        # create an empty fig and ax and add data later
        fig, ax = plt.subplots(figsize=mnet.style.figure_size, dpi=mnet.style.dpi)

    # draw network nodes
    if mnet.node_loaded:
        ax.scatter(mnet.node.x_coords,
                   mnet.node.y_coords,
                   marker=mnet.style.node_style.markers['other'],
                   c=mnet.style.node_style.colors['other'],
                   s=mnet.style.node_style.size,
                   edgecolors=mnet.style.node_style.edgecolors,
                   zorder=2)

    # draw network links
    if mnet.link_loaded:
        ax.add_collection(
            LineCollection(mnet.link.link_coords,
                           colors=mnet.style.link_style.linecolor,
                           linewidths=mnet.style.link_style.linewidth,
                           zorder=1))

    # draw network pois
    if mnet.POI_loaded:
        ax.add_collection(
            PolyCollection(mnet.POI.poi_coords,
                           alpha=0.7,
                           facecolors=mnet.style.poi_style.facecolor,
                           edgecolors=mnet.style.poi_style.edgecolor,
                           zorder=0))

    ax.autoscale_view()
    plt.xlabel('x_coord')
    plt.ylabel('y_coord')
    type_label = ', '.join(map(str, poi_type_)) or 'all'
    _set_default_title(ax, f'Points of Interest by Type ({type_label})')
    fig.tight_layout()

    if isSave2png:
        path_figure = generate_absolute_path(
            file_name="network_by_poi_type.png",
            folder_name=path2linux(os.path.join(output_dir, "p4g_fig_results")))
        fig.savefig(path_figure)
        print(f"The image has been saved to the designated location: {path_figure}")

    return fig


def show_network_by_poi_production_distribution(mnet: MultiNet,
                                                fig_obj: plt = None,
                                                isSave2png: bool = True,
                                                output_dir: str = None) -> plt:
    """draw network according to the distribution of poi production

    Args:
        mnet (MultiNet): MultiNet object
        fig_obj (plt): figure object (plt). If not None, will continue to draw
            elements on the existing figure object. Defaults to None.
        isSave2png (bool): if True, save the figure to a png file. Defaults to True.
        output_dir (str): directory to save the figure. Defaults to None, which means the current working directory.

    Returns:
        plt: figure object with the drawn network, or None if no usable production values exist.
    """

    if output_dir is None:
        output_dir = Path.cwd()
    if not Path(output_dir).exists():
        output_dir = Path.cwd()

    if not mnet.POI_loaded:
        print("ValueError: POI layer is not loaded in the MultiNet object. "
              "Please load the POI layer before calling this function.")
        return

    try:
        extract_coordinates_by_poi_attr_distribution(mnet=mnet, column='production')
    except ValueError as error:
        print(f"Skipping POI production distribution. {error}")
        return

    if fig_obj:
        # get ax from fog_obj and add more data later
        ax = fig_obj.gca()
        fig = fig_obj
    else:
        # create an empty fig and ax and add data later
        fig, ax = plt.subplots(figsize=mnet.style.figure_size, dpi=mnet.style.dpi)

    # draw network nodes
    if mnet.node_loaded:
        ax.scatter(mnet.node.x_coords,
                   mnet.node.y_coords,
                   marker=mnet.style.node_style.markers['other'],
                   c=mnet.style.node_style.colors['other'],
                   s=mnet.style.node_style.size,
                   edgecolors=mnet.style.node_style.edgecolors,
                   zorder=2)

    # draw network links
    if mnet.link_loaded:
        ax.add_collection(
            LineCollection(mnet.link.link_coords,
                           colors=mnet.style.link_style.linecolor,
                           linewidths=mnet.style.link_style.linewidth,
                           zorder=1))

    # draw network pois
    if mnet.POI_loaded:
        poly_coll = PolyCollection(mnet.POI.poi_coords,
                                   alpha=0.7,
                                   array=np.array(mnet.POI.attr_distribution),
                                   cmap=mnet.style.cmap,
                                   edgecolors=mnet.style.poi_style.edgecolor,
                                   zorder=0)
        ax.add_collection(poly_coll)
        fig.colorbar(poly_coll, ax=ax)

    ax.autoscale_view()
    plt.xlabel('x_coord')
    plt.ylabel('y_coord')
    _set_default_title(ax, 'POI Trip Production Distribution')
    fig.tight_layout()

    if isSave2png:
        path_figure = generate_absolute_path(
            file_name="network_by_poi_production_distribution.png",
            folder_name=path2linux(os.path.join(output_dir, "p4g_fig_results")))
        fig.savefig(path_figure)
        print(f"The image has been saved to the designated location: {path_figure}")

    return fig


def show_network_by_poi_attraction_distribution(mnet: MultiNet,
                                                fig_obj: plt = None,
                                                isSave2png: bool = True,
                                                output_dir: str = None) -> plt:
    """draw network according to the distribution of poi attraction

    Args:
        mnet (MultiNet): MultiNet object
        fig_obj (plt): figure object (plt). If not None, will continue to draw
            elements on the existing figure object. Defaults to None.
        isSave2png (bool): if True, save the figure to a png file. Defaults to True.
        output_dir (str): directory to save the figure. Defaults to None, which means the current working directory.

    Returns:
        plt: figure object with the drawn network, or None if no usable attraction values exist.
    """

    if output_dir is None:
        output_dir = Path.cwd()
    if not Path(output_dir).exists():
        output_dir = Path.cwd()

    if not mnet.POI_loaded:
        print("ValueError: POI layer is not loaded in the MultiNet object. "
              "Please load the POI layer before calling this function.")
        return

    try:
        extract_coordinates_by_poi_attr_distribution(mnet=mnet, column='attraction')
    except ValueError as error:
        print(f"Skipping POI attraction distribution. {error}")
        return

    if fig_obj:
        # get ax from fog_obj and add more data later
        ax = fig_obj.gca()
        fig = fig_obj
    else:
        # create an empty fig and ax and add data later
        fig, ax = plt.subplots(figsize=mnet.style.figure_size, dpi=mnet.style.dpi)

    # draw network nodes
    if mnet.node_loaded:
        ax.scatter(mnet.node.x_coords,
                   mnet.node.y_coords,
                   marker=mnet.style.node_style.markers['other'],
                   c=mnet.style.node_style.colors['other'],
                   s=mnet.style.node_style.size,
                   edgecolors=mnet.style.node_style.edgecolors,
                   zorder=2)

    # draw network links
    if mnet.link_loaded:
        ax.add_collection(
            LineCollection(mnet.link.link_coords,
                           colors=mnet.style.link_style.linecolor,
                           linewidths=mnet.style.link_style.linewidth,
                           zorder=1))

    # draw network pois
    if mnet.POI_loaded:
        poly_coll = PolyCollection(mnet.POI.poi_coords,
                                   alpha=0.7,
                                   array=np.array(mnet.POI.attr_distribution),
                                   cmap=mnet.style.cmap,
                                   edgecolors=mnet.style.poi_style.edgecolor,
                                   zorder=0)
        ax.add_collection(poly_coll)
        fig.colorbar(poly_coll, ax=ax)

    ax.autoscale_view()
    plt.xlabel('x_coord')
    plt.ylabel('y_coord')
    _set_default_title(ax, 'POI Trip Attraction Distribution')
    fig.tight_layout()

    if isSave2png:
        path_figure = generate_absolute_path(
            file_name="network_by_poi_attraction_distribution.png",
            folder_name=path2linux(os.path.join(output_dir, "p4g_fig_results")))
        fig.savefig(path_figure)
        print(f"The image has been saved to the designated location: {path_figure}")

    return fig


def show_network_demand_matrix_heatmap(mnet: MultiNet,
                                       annot: bool = False,
                                       isSave2png: bool = True,
                                       output_dir: str = None) -> plt:
    """Plot trip volumes by origin and destination zone.

    Args:
        mnet (MultiNet): MultiNet object
        annot (bool): If True, write the data value in each cell. Defaults to False.
        isSave2png (bool): If True, save the figure to a png file. Defaults to True.
        output_dir (str): Directory to save the figure. Defaults to None.

    Returns:
        matplotlib.pyplot: The pyplot module with the heatmap as its current figure.
    """

    if output_dir is None:
        output_dir = Path.cwd()
    if not Path(output_dir).exists():
        output_dir = Path.cwd()

    # check deamnd value is dataframe or not
    if not isinstance(mnet.demand.value, pd.DataFrame):
        print("ValueError: demand must include 'o_zone_id', 'd_zone_id' and 'volume' columns")
        return

    # get total number of zones
    mnet.demand.update_demand_matrix()

    max_vol = mnet.demand.demand_matrix.max().max()
    min_vol = mnet.demand.demand_matrix.min().min()
    # labels = [str(i) for i in zone_id_list]
    # df = pd.DataFrame(mnet.demand.demand_matrix, index=labels, columns=labels)

    plt.figure(figsize=(mnet.style.figure_size), dpi=mnet.style.dpi)
    ax = sns.heatmap(data=mnet.demand.demand_matrix,
                     annot=annot,
                     cmap=mnet.style.cmap,
                     vmax=max_vol,
                     vmin=min_vol)

    sns.set_theme(font_scale=1.5)
    plt.rc('font', family='Times New Roman', size=6)
    plt.xlabel('d_zone_id')
    plt.ylabel('o_zone_id')

    # set x labels on top of the heatmap, rotate 0 degree
    ax.xaxis.set_ticks_position('top')
    ax.xaxis.set_tick_params(rotation=90)
    ax.yaxis.set_tick_params(rotation=0)
    _set_default_title(ax, 'Origin-Destination Demand Matrix')
    ax.figure.tight_layout()

    if isSave2png:
        path_figure = generate_absolute_path(
            file_name="network_by_demand_matrix_heatmap.png",
            folder_name=path2linux(os.path.join(output_dir, "p4g_fig_results")))
        plt.savefig(path_figure)
        print(f"The image has been saved to the designated location: {path_figure}")

    return plt


def show_network_by_demand_OD(mnet: MultiNet,
                              load_zone: bool = True,
                              load_network: bool = False,
                              fig_obj: plt = None,
                              isSave2png: bool = True,
                              output_dir: str = None) -> plt:
    """Plot origin-destination demand flows on a map.

    Args:
        mnet (MultiNet): MultiNet object
        load_zone (bool): if True, draw the zone grid. Defaults to True.
        load_network (bool): if True, draw the network as the background. Defaults to False
        fig_obj (plt): figure object (plt). If not None, will continue to draw elements on the existing figure object.
        isSave2png (bool): if True, save the figure to a png file. Defaults to True.
        output_dir (str): directory to save the figure. Defaults to None, which means the current working directory.

    Returns:
        plt: figure object with the drawn network
    """

    if output_dir is None:
        output_dir = Path.cwd()
    if not Path(output_dir).exists():
        output_dir = Path.cwd()

    if not mnet.demand_loaded:
        print("No geometry data in demand.csv, will not draw demand OD flow")
        return

    extract_coordinates_by_demand_OD(mnet, load_zone, load_network)

    if fig_obj:
        # get ax from fog_obj and add more data later
        ax = fig_obj.gca()
        fig = fig_obj
    else:
        # create an empty fig and ax and add data later
        fig, ax = plt.subplots(figsize=mnet.style.figure_size, dpi=mnet.style.dpi)

    if load_network:
        # draw network nodes
        if mnet.node_loaded:
            ax.scatter(mnet.node.x_coords,
                       mnet.node.y_coords,
                       marker=mnet.style.node_style.markers['other'],
                       c=mnet.style.node_style.colors['other'],
                       s=mnet.style.node_style.size,
                       edgecolors=mnet.style.node_style.edgecolors,
                       zorder=2)
        # draw network links
        if mnet.link_loaded:
            ax.add_collection(
                LineCollection(mnet.link.link_coords,
                               colors=mnet.style.link_style.linecolor,
                               linewidths=mnet.style.link_style.linewidth,
                               zorder=1))
        # draw network pois
        if mnet.POI_loaded:
            ax.add_collection(
                PolyCollection(mnet.POI.poi_coords,
                               alpha=0.7,
                               facecolors=mnet.style.poi_style.facecolor,
                               edgecolors=mnet.style.poi_style.edgecolor,
                               zorder=0))
    if load_zone:
        ax.add_collection(
            PolyCollection(mnet.zone.zone_coords,
                           facecolors='none',
                           linewidths=mnet.style.zone_style.linewidth,
                           edgecolors=mnet.style.zone_style.edgecolor,
                           zorder=3)
        )
        if mnet.zone.zone_names is not None:
            for label in mnet.zone.zone_names:
                ax.annotate(
                    str(label[0]),
                    xy=(label[1], label[2]),
                    xytext=(label[1], label[2]),
                    weight='bold',
                    color=mnet.style.zone_style.fontcolor,
                    fontsize=mnet.style.zone_style.fontsize)

    # plot network demand flow
    w = np.array(mnet.demand.demand_OD_vol) / max(mnet.demand.demand_OD_vol) * 4.5 + 0.5
    ax.add_collection(LineCollection(mnet.demand.demand_OD_coords, colors='orange', linewidths=w, zorder=2))

    # add legend
    proxies = [Line2D([0, 1], [0, 1], color='orange', linewidth=0.5),
               Line2D([0, 1], [0, 1], color='orange', linewidth=5)]
    ax.legend(proxies, ['%s:%.4f' % ('volume', min(mnet.demand.demand_OD_vol)),
                        '%s:%.4f' % ('volume', max(mnet.demand.demand_OD_vol))])
    # set axis
    ax.autoscale_view()
    plt.xlabel('x_coord')
    plt.ylabel('y_coord')
    _set_default_title(ax, 'Origin-Destination Demand Flows')
    fig.tight_layout()

    if isSave2png:
        path_figure = generate_absolute_path(
            file_name="network_by_demand_od.png",
            folder_name=path2linux(os.path.join(output_dir, "p4g_fig_results")))
        fig.savefig(path_figure)
        print(f"The image has been saved to the designated location: {path_figure}")

    return fig
