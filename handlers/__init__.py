from . import block, fallback, letters, start

# order matters: fallback must be last
routers = (start.router, letters.router, block.router, fallback.router)
