import obsws_python as obs

from time import sleep
import queue



class OBSController:
    def __init__(self, **kwargs):
        self.source_host = kwargs.get('source_host', 'localhost')
        self.source_port = kwargs.get('source_port', 4455)
        self.source_password = kwargs.get('source_password', 'CRbIOdHVgnWQy7H6')
        self.dest_host = kwargs.get('dest_host', '10.10.20.198')
        self.dest_port = kwargs.get('dest_port', 4455)
        self.dest_password = kwargs.get('dest_password', 'CRbIOdHVgnWQy7H6')
        self.reqclient = obs.ReqClient(host=self.dest_host, port=self.dest_port, password=self.dest_password)
        self.eventclient = obs.EventClient(host=self.source_host, port=self.source_port, password=self.source_password)
        self.scene_queue = queue.Queue()
        try:
            self.reqclient.get_version()
            print("Connected to OBS WebSocket server.")
        except obs.exceptions.ConnectionFailure:
            print("Failed to connect to OBS WebSocket server.")

    def switch_scene(self, scene_name, delay: float = 0):
        ''' Change OBS scene '''
        try:
            sleep(delay)
            self.reqclient.set_current_program_scene(scene_name)
            print(f"Switched to scene: {scene_name}")
        except obs.exceptions.ObsError as e:
            print(f"Error switching scene: {e}")

    def get_current_scene(self):
        try:
            response = self.reqclient.get_current_program_scene().current_program_scene_name
            return response
        except Exception as e:
            print(f"Error getting current scene: {e}")
            return None

    def event_loop(self):
        self.eventclient.callback.register(self.on_current_program_scene_changed)

    def on_current_program_scene_changed(self, event):
        print(f"Current program scene changed to: {event.scene_name}")
        self.scene_queue.put(event.scene_name)

    async def get_que_scene(self):
        if not self.scene_queue.empty():
            print(f"Retrieved scene from queue: {self.scene_queue.queue[0]}")
            return self.scene_queue.get()
        return None