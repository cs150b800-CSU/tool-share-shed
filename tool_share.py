"""Maple Street Tool Share: which tools are in the shed, and who has the rest."""

TOOLS = [
    ['Red drill', 'drill', 'out', 'Priya'],
    ['Long ladder', 'ladder', 'in', ''],
    ['Blue drill', 'drill', 'in', ''],
    ['Hand saw', 'saw', 'out', 'Marcus'],
    ['Step ladder', 'ladder', 'in', ''],
    ['Jigsaw', 'saw', 'in', ''],
]


def checked_out(tools):
    """Return the names of the tools that are out, in shed order.

    >>> checked_out(TOOLS)
    ['Red drill', 'Hand saw']
    >>> checked_out([])
    []
    """
    names = []
    for tool in tools:
        if tool[2] == 'out':
            names.append(tool[0])
    return names


def available_tools(tools, kind):
    """Return the names of the tools of one kind that are in the shed, in shed order.

    >>> available_tools(TOOLS, 'drill')
    ['Blue drill']
    >>> available_tools(TOOLS, 'ladder')
    ['Long ladder', 'Step ladder']
    >>> available_tools(TOOLS, 'saw')
    ['Jigsaw']
    >>> available_tools(TOOLS, 'sander')
    []
    """
    names = []
    for tool in tools:
        if tool[1] == kind and tool[2] == 'in':
            names.append(tool[0])
    return names


if __name__ == "__main__":
    import doctest
    doctest.testmod()
