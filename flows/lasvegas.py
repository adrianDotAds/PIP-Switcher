# lasvegas.py

# --- Standard Library Imports ---
import json

# Get current path and append to sys.path
# import os
# import sys
# current_dir = os.path.dirname(os.path.abspath(__file__))
# parent_dir = os.path.dirname(current_dir)
# if parent_dir not in sys.path:
#     sys.path.insert(0, parent_dir)


def configure_lasvegas(conf):
    # with open(os.path.join(parent_dir, 'conf.json'), 'r') as f:
    #     conf = json.load(f)

    conf["track_map"] = "lasvegas"

    conf['source_obs_config']['ip_address'] = '10.10.20.103'
    conf['source_obs_config']['port'] = 4455
    conf['source_obs_config']['password'] = 'FobqjuIetAAFDeEH'

    conf['source_obs_config']['scenes']['last_scene'] = 'Track with End'
    conf['source_obs_config']['scenes']['ads_scene'] = 'ADS0'
    conf['source_obs_config']['scenes']['idle_scene'] = 'IDLE1'

    conf['destination_obs_config']['ip_address'] = '10.10.20.156'
    conf['destination_obs_config']['port'] = 4456
    conf['destination_obs_config']['password'] = 'yyId4hvBOQ3Z0GXt'

    conf['destination_obs_config']['scenes']['last_scene'] = 'Track With Half Body'
    conf['destination_obs_config']['scenes']['ads_scene'] = 'Half Body'
    conf['destination_obs_config']['scenes']['idle_scene'] = 'Clean Track'
    data_to_load = conf

    return data_to_load


    # with open(os.path.join(parent_dir, 'conf.json'), 'w') as f:
    #     json.dump(data_to_load, f, indent=4)