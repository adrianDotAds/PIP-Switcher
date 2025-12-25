# main.py

# Standard Library Imports ---
import asyncio
import threading
import json
from time import sleep
import queue
import sys
import os

# -- FastAPI Imports ---
from fastapi import FastAPI, WebSocket
from fastapi.middleware.cors import CORSMiddleware

# --- Folder Imports ---
from utils import *
from flows import *

# --- Globals ---
global conf, obs_obj, path  # Load configuration from conf.json
conf = None
obs_obj = None
path = None


app = FastAPI()
app.add_middleware(
    CORSMiddleware,
    allow_origins=["*"],
    allow_credentials=True,
    allow_methods=["*"],
    allow_headers=["*"],
)

def resource_path(relative_path):
    try:
        base_path = sys._MEIPASS
    except Exception:
        base_path = os.path.abspath(".")

    return os.path.join(base_path, relative_path)

path = resource_path("conf.json") # The arg needed here is the json filename for config, usually config.json
with open(path, 'r') as f:
    conf = json.load(f)

async def main():
    ''' Main Function '''
    global conf, obs_obj, path
    # Babaguhin yung function needed based sa track na irurun
    conf = lasvegas.configure_lasvegas(conf)

    # with open(path, 'w') as f:
    #     json.dump(conf, f, indent=4)

    # with open(path, 'r') as f:
    #     conf = json.load(f)

    # Initialize OBS Controller
    obs_obj = obs_utils.OBSController(
        source_host=conf.get('source_obs_config', {}).get('ip_address', 'localhost'),
        source_port=conf.get('source_obs_config', {}).get('port', 4455),
        source_password=conf.get('source_obs_config', {}).get('password', ''),
        dest_host=conf.get('destination_obs_config', {}).get('ip_address', 'localhost'),
        dest_port=conf.get('destination_obs_config', {}).get('port', 4455),
        dest_password=conf.get('destination_obs_config', {}).get('password', ''),
                            )
    
    # --- Start Event Loop ---
    print("Starting OBS event loop...")
    obs_obj.event_loop()
    print("OBS event loop started.")
    
    await asyncio.gather(
        get_que_scenes()
    )

async def get_que_scenes():
    while True:
        scene = await obs_obj.get_que_scene()
        if scene == conf['source_obs_config']['scenes']['last_scene']:
            obs_obj.switch_scene(conf['destination_obs_config']['scenes']['last_scene'])
        elif scene == conf['source_obs_config']['scenes']['ads_scene']:
            obs_obj.switch_scene(conf['destination_obs_config']['scenes']['ads_scene'])
        elif scene == conf['source_obs_config']['scenes']['idle_scene']:
            obs_obj.switch_scene(conf['destination_obs_config']['scenes']['idle_scene'])
        elif scene is not None:
            print(f"Unmapped scene received: {scene}")
        # else:
        #     print("No new scene in queue.")
        await asyncio.sleep(1)


if __name__ == "__main__":
    try:
        asyncio.run(main())
    except KeyboardInterrupt:
        print("Shutting down...")
        sys.exit(0)