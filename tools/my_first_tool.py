from smolagents import tool

@tool 

# I hope Ammo Ehab doesn't see this tool :)
def cm_to_meter(value:int)-> int: # it's important to specify the return type
    # Keep this format for the tool description / args description but feel free to modify the tool
    """A tool to convert centimeters to meter.
    
    Args:
        value: the cm value which will be converted into meters
    """
    return value / 100