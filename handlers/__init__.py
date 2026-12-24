from . import letters, menu

# order matters: menu first, letters has the fallback
routers = (menu.router, letters.router)
