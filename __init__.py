from zim.plugins import PluginClass

class ZimMarkdownPaste(PluginClass):
    '''
    Zim Markdown Paste plugin info
    '''
    plugin_info = {
        'name': 'Zim Markdown Paste', # T: plugin name
        'description': _(
            'Paste markdown contents from clipboard \n'
            'converting it to zim syntax using.\n'
            'pandoc.\n'
        ), # T: plugin description
        'author': 'Aalhad Saraf',
        'version': '0.1.0'
    }

    def __init__(self):
        PluginClass.__init__(self)
        print("Bello World Plugin loaded")
