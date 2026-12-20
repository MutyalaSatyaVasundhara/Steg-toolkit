class PluginManager:
    def __init__(self):
        self.plugins = {}

    def register_plugin(self, plugin):
        self.plugins[plugin.name] = plugin

    def get_plugins(self):
        return self.plugins.values()
    
    def get_plugin(self, name):
        return self.plugins.get(name)

    def find_plugin_for_format(self, file_format):
        file_format = file_format.lower()
        for plugin in self.plugins.values():
            supported = [fmt.lower() for fmt in plugin.supported_formats()]

            if file_format in supported:
                return plugin

        return None