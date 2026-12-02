# -*- coding:utf-8 -*-
##############################################################
# Created Date: Monday, December 5th 2022
# Contact Info: luoxiangyong01@gmail.com
# Author/Copyright: Mr. Xiangyong Luo
##############################################################

from .utility_lib import Style
from shapely.wkt import loads
from shapely.geometry import MultiPolygon, Polygon
import numpy as np
import pandas as pd


class Node:
    def __init__(self):
        self.value = None  # dataframe
        self.x_coords = None
        self.y_coords = None

    def update_coords(self, column: str = '', values: list = []) -> None:
        """extract node coordinates from node dataset

        Args:
            column (str): node ID set to be extracted
            values (list): Need to be specified
        """

        if values:
            res = self.value[self.value[column].isin(values)]
            self.x_coords = res['x_coord'].tolist()
            self.y_coords = res['y_coord'].tolist()
        else:
            self.x_coords = self.value['x_coord'].tolist()
            self.y_coords = self.value['y_coord'].tolist()


class Link:
    def __init__(self):
        self.value = None  # dataframe
        self.link_coords = []
        self.node_id_list = []
        self.attr_distribution = []

    def convert_str_to_geometry(self) -> None:
        # load a link geometry from a WKT string.
        self.value['geometry'] = self.value['geometry'].map(lambda x: loads(x))

    def extract_link_modes(self) -> None:
        # create link modes information from link dataset
        self.value['auto'] = self.value['allowed_uses'].map(lambda x: "auto" in x.split(';'))
        self.value['bike'] = self.value['allowed_uses'].map(lambda x: "bike" in x.split(';'))
        self.value['walk'] = self.value['allowed_uses'].map(lambda x: "walk" in x.split(';'))
        self.value['railway'] = self.value['allowed_uses'].map(lambda x: "railway" in x.split(';'))
        self.value.drop(columns=['allowed_uses'], inplace=True)

    def update_coords_by_link_modes(self, modes: list) -> None:
        # extract link coordinates of specified network mode from link dataset
        if 'all' in modes:
            self.link_coords = self.value['geometry'].map(lambda x: np.array(list(x.coords))).tolist()
            self.node_id_list = self.value['from_node_id'].tolist() + self.value['to_node_id'].tolist()
            self.ID = []
        else:
            if 'allowed_uses' not in self.value.columns:
                raise ValueError("link.csv needs an 'allowed_uses' column to filter links by mode.")

            allowed_uses = self.value['allowed_uses'].astype('string').fillna('')
            link_modes = allowed_uses.str.strip().str.split(r'\s*;\s*')
            link_coords = []
            node_ids = []
            for mode in modes:
                matches_mode = link_modes.map(lambda uses, requested_mode=mode: requested_mode in uses)
                matching_links = self.value[matches_mode]
                link_coords.extend(
                    matching_links['geometry'].map(lambda geometry: np.array(list(geometry.coords)))
                )
                node_ids.extend(matching_links['from_node_id'])
                node_ids.extend(matching_links['to_node_id'])

            if not link_coords:
                available_modes = sorted(set(link_modes.explode().dropna()) - {''})
                available_modes_text = ', '.join(available_modes) or 'none'
                raise ValueError(
                    f"No links in link.csv match the requested modes {modes}. "
                    f"Available modes in 'allowed_uses' are {available_modes_text}."
                )

            self.link_coords = link_coords
            self.node_id_list = list(set(node_ids))

    def update_coords_by_link_types(self, link_types: list) -> None:
        # extract link coordinates of specified link types from link dataset
        node_id_list = []
        try:
            res = self.value[self.value['facility_type'].isin(link_types)]
        except Exception:
            res = self.value[self.value['link_type'].isin(link_types)]

        self.link_coords.extend(res['geometry'].map(lambda x: np.array(list(x.coords))).tolist())
        node_id_list.extend(res['from_node_id'].tolist() + res['to_node_id'].tolist())
        self.node_id_list = list(set(self.node_id_list))

    def update_coords_by_float_attr(self, column: str, min_v: int, max_v: int) -> None:
        # extract link coordinates of specified network link attributes range from link dataset
        res = self.value[(self.value[column] >= min_v) & (self.value[column] <= max_v)]
        self.link_coords = res['geometry'].map(lambda x: np.array(list(x.coords))).tolist()
        f_n = res['from_node_id'].tolist()
        t_n = res['to_node_id'].tolist()
        self.node_id_list = list(set(f_n + t_n))

    def update_coords_by_attr_distribution(self, column: str) -> None:
        values = pd.to_numeric(self.value[column], errors='coerce')
        valid_rows = np.isfinite(values) & (values >= 0)
        if not valid_rows.any():
            raise ValueError(f"link.csv has no finite, non-negative '{column}' values.")

        self.link_coords = self.value.loc[valid_rows, 'geometry'].map(
            lambda geometry: np.array(list(geometry.coords))
        ).tolist()
        self.attr_distribution = values.loc[valid_rows].tolist()


class POI:
    def __init__(self):
        self.value = None  # dataframe
        self.poi_coords = None

    def convert_str_to_geometry(self) -> None:
        # load a POI geometry from a WKT string.

        self.value['geometry'] = self.value['geometry'].map(lambda x: loads(x))

    def update_coords_by_poi_type(self, poi_type: list = []) -> None:
        # extract POI boundary coordinates from POI dataset

        def convert_geometry_to_list(geometry):
            coords = []
            if isinstance(geometry, MultiPolygon):
                for geom in geometry.geoms:
                    coords.extend(geom.exterior.coords[:-1])
            elif isinstance(geometry, Polygon):
                coords = list(geometry.exterior.coords)
            return coords
        if len(poi_type):
            res = self.value[(self.value['building'].isin(poi_type))
                             | (self.value['amenity'].isin(poi_type))
                             | (self.value['leisure'].isin(poi_type))]
            self.poi_coords = res['geometry'].map(lambda x, func=convert_geometry_to_list: func(x)).tolist()
        else:
            self.poi_coords = self.value['geometry'].map(lambda x, func=convert_geometry_to_list: func(x)).tolist()

    def update_coords_by_attr_distribution(self, column: str, rate: float = 1.0) -> None:
        def convert_geometry_to_list(geometry):
            coords = []
            if isinstance(geometry, MultiPolygon):
                for geom in geometry.geoms:
                    coords.extend(geom.exterior.coords[:-1])
            elif isinstance(geometry, Polygon):
                coords = list(geometry.exterior.coords)
            return coords

        values = pd.to_numeric(self.value[column], errors='coerce')
        valid_rows = np.isfinite(values) & (values >= 0)
        if not valid_rows.any():
            raise ValueError(f"poi.csv has no finite, non-negative '{column}' values.")

        valid_pois = self.value.loc[valid_rows, ['geometry']].copy()
        valid_pois[column] = values.loc[valid_rows]
        ranked_pois = valid_pois.sort_values(column, ascending=False, kind='stable')
        selected_count = round(rate * len(self.value))
        selected_pois = ranked_pois.iloc[:selected_count]
        self.poi_coords = selected_pois['geometry'].map(convert_geometry_to_list).tolist()
        self.attr_distribution = selected_pois[column].tolist()


class Demand:
    def __init__(self):
        self.value = None  # dataframe
        self.demand_matrix = None
        self.demand_OD_coords = None
        self.demand_OD_vol = None

    def convert_str_to_geometry(self) -> None:
        # load a POI geometry from a WKT string.
        self.value['geometry'] = self.value['geometry'].map(lambda x: loads(x))

    def update_demand_matrix(self, zone_id_list: list = None) -> None:

        zone_from = self.value["o_zone_id"].tolist()
        zone_to = self.value["d_zone_id"].tolist()
        zone_id_list = list(set(zone_from + zone_to))

        # create an empty dataframe with zone_id_list as index and columns
        demand_matrix = pd.DataFrame(
            0.0,
            index=[str(i) for i in zone_id_list],
            columns=[str(i) for i in zone_id_list],
        )
        for row in range(self.value.shape[0]):
            o_zone_id = self.value['o_zone_id'][row]
            d_zone_id = self.value['d_zone_id'][row]
            vol = self.value['volume'][row]
            demand_matrix.loc[str(o_zone_id), str(d_zone_id)] = float(vol)
        self.demand_matrix = demand_matrix

    def update_coords(self):
        res = self.value[self.value['volume'] > 0]
        self.demand_OD_coords = res['geometry'].map(lambda x: np.array(list(x.coords))).tolist()
        self.demand_OD_vol = res['volume'].tolist()


class Zone:
    def __init__(self):
        self.value = None  # dataframe
        self.zone_coords = None
        self.zone_names = None

    def convert_str_to_geometry(self) -> None:
        # load a POI geometry from a WKT string.
        try:
            self.value['geometry'] = self.value['geometry'].map(lambda x: loads(x))
        except Exception:
            self.value['geometry'] = self.value['boundary'].map(lambda x: loads(x))

    def update_coords(self):
        self.zone_coords = self.value['geometry'].map(lambda x: np.array(list(x.exterior.coords))).tolist()
        # self.zone_names = self.value[['name', 'centroid_x', 'centroid_y']].values.tolist()


class Lane:
    def __init__(self):
        self.value = None  # dataframe
        self.lane_coords = None

    def convert_str_to_geometry(self) -> None:
        # load a POI geometry from a WKT string.
        self.value['geometry'] = self.value['geometry'].map(lambda x: loads(x))

    def update_coords(self):
        self.lane_coords = self.value['geometry'].map(lambda x: np.array(list(x.exterior.coords))).tolist()


class Movement:
    def __init__(self):
        self.value = None  # dataframe
        self.movement_coords = None

    def convert_str_to_geometry(self) -> None:
        # load a POI geometry from a WKT string.
        self.value['geometry'] = self.value['geometry'].map(lambda x: loads(x))

    def update_coords(self):
        self.movement_coords = self.value['geometry'].map(lambda x: np.array(list(x.exterior.coords))).tolist()


class Location:
    def __init__(self):
        self.value = None  # dataframe
        self.location_coords = None

    def update_coords(self, column: str = '', values: list = []) -> None:
        """extract node coordinates from node dataset

        Args:
            column (str): node ID set to be extracted
            values (list): Need to be specified
        """

        if values:
            res = self.value[self.value[column].isin(values)]
            self.x_coords = res['x_coord'].tolist()
            self.y_coords = res['y_coord'].tolist()
        else:
            self.x_coords = self.value['x_coord'].tolist()
            self.y_coords = self.value['y_coord'].tolist()


class Geometry:
    def __init__(self):
        self.value = None  # dataframe
        self.geometry_coords = None

    def convert_str_to_geometry(self) -> None:
        # load a POI geometry from a WKT string.
        self.value['geometry'] = self.value['geometry'].map(lambda x: loads(x))

    def update_coords(self):
        self.geometry_coords = self.value['geometry'].map(lambda x: np.array(list(x.exterior.coords))).tolist()


class MultiNet:
    def __init__(self):
        self.style = Style()

        self.node = Node()  # Node
        self.link = Link()  # Link
        self.POI = POI()  # POI
        self.demand = Demand()  # Demand
        self.zone = Zone()  # zone

        self.geometry = Geometry()  # geometry for GMNS element
        self.location = Location()  # location for GMNS element
        self.lane = Lane()  # lane for GMNS element
        self.movement = Movement()  # movement for GMNS element

        self.node_loaded = False
        self.link_loaded = False
        self.POI_loaded = False
        self.demand_loaded = False
        self.zone_loaded = False
        self.geometry_loaded = False
        self.location_loaded = False
        self.lane_loaded = False
        self.movement_loaded = False
